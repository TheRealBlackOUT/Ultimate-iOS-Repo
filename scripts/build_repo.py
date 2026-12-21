#!/usr/bin/env python3
"""Fetch listed app sources and build a deduplicated AltStore-compatible repo."""

import json
import os
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlparse
from urllib.request import Request, urlopen


ROOT = Path(__file__).resolve().parents[1]
SOURCE_LIST = ROOT / "sources.txt"
MAX_RESPONSE_BYTES = 32 * 1024 * 1024
TIMEOUT_SECONDS = 30


def fetch_json(url):
    if urlparse(url).scheme != "https":
        raise ValueError("only HTTPS source URLs are allowed")

    request = Request(
        url,
        headers={
            "Accept": "application/json",
            "User-Agent": "Ultimate iOS Repo source aggregator",
        },
    )
    with urlopen(request, timeout=TIMEOUT_SECONDS) as response:
        body = response.read(MAX_RESPONSE_BYTES + 1)
    if len(body) > MAX_RESPONSE_BYTES:
        raise ValueError(f"response exceeds {MAX_RESPONSE_BYTES} bytes")
    return json.loads(body.decode("utf-8-sig"))


def write_json(path, value):
    path.write_text(
        json.dumps(value, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def fetch_source(url):
    try:
        return fetch_json(url), None
    except (
        HTTPError,
        URLError,
        TimeoutError,
        UnicodeDecodeError,
        json.JSONDecodeError,
        OSError,
        ValueError,
    ) as error:
        return None, f"{type(error).__name__}: {error}"


def main():
    urls = [
        line.strip()
        for line in SOURCE_LIST.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.lstrip().startswith("#")
    ]
    apps = []
    app_sources = {}
    seen = {}
    duplicate_count = 0
    statuses = []

    with ThreadPoolExecutor(max_workers=10) as pool:
        results = list(pool.map(fetch_source, urls))

    for url, (data, error) in zip(urls, results):
        status = {"url": url, "ok": False, "apps_found": 0, "apps_added": 0}
        if error is None:
            if isinstance(data, dict):
                source_apps = data.get("apps", [])
                if not isinstance(source_apps, list):
                    status["error"] = "ValueError: top-level 'apps' value is not an array"
                    statuses.append(status)
                    continue
            else:
                source_apps = []

            status["ok"] = True
            for app in source_apps:
                if not isinstance(app, dict):
                    continue
                status["apps_found"] += 1
                bundle_id = app.get("bundleIdentifier")
                if not isinstance(bundle_id, str) or not bundle_id:
                    continue
                if bundle_id in seen:
                    duplicate_count += 1
                    app_sources[bundle_id]["alsoFoundAt"].append(url)
                    continue

                seen[bundle_id] = url
                apps.append(app)
                app_sources[bundle_id] = {
                    "primarySource": url,
                    "alsoFoundAt": [],
                }
                status["apps_added"] += 1
        else:
            status["error"] = error
        statuses.append(status)

    successful = sum(source["ok"] for source in statuses)
    failed = len(statuses) - successful
    write_json(
        ROOT / "ultimate.json",
        {
            "name": "Ultimate iOS Repo",
            "identifier": "com.therealblackout.justarandomrepo.ultimate",
            "subtitle": "Combined app catalog for Ksign and Feather",
            "description": "Merged app listings. Download link and signing availability are not verified.",
            "apps": apps,
        },
    )
    write_json(ROOT / "app-sources.json", app_sources)
    write_json(
        ROOT / "source-status.json",
        {
            "complete": failed == 0,
            "totalSources": len(statuses),
            "successfulSources": successful,
            "failedSources": failed,
            "uniqueApps": len(apps),
            "duplicateAppsSkipped": duplicate_count,
            "sources": statuses,
        },
    )

    summary_file = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary_file:
        summary_path = Path(summary_file)
        failures = [source for source in statuses if not source["ok"]]
        with summary_path.open("a", encoding="utf-8") as summary:
            summary.write(
                f"## Ultimate repo fetch\n\n"
                f"- Sources: {successful}/{len(statuses)} fetched successfully\n"
                f"- Unique app listings: {len(apps)}\n"
                f"- Duplicate apps skipped: {duplicate_count}\n"
                f"- Download URLs and signing availability are not verified.\n"
            )
            if failures:
                summary.write("\n### Failed sources\n\n")
                for source in failures:
                    summary.write(f"- `{source['url']}` — {source['error']}\n")

    print(
        f"Fetched {successful}/{len(statuses)} sources; "
        f"merged {len(apps)} unique app listings; skipped {duplicate_count} duplicates."
    )
    if failed:
        print(
            f"Warning: {failed} source(s) failed; see source-status.json.",
            file=sys.stderr,
        )
    if not apps:
        print("No app records were found in the fetched sources.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
