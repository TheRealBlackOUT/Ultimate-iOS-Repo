# Ultimate iOS Repo

A combined AltStore-compatible app source for Ksign and Feather.

## Add the repo

Copy this URL and add it in the app as a **Source**:

```text
https://raw.githubusercontent.com/TheRealBlackOUT/Ultimate-iOS-Repo/main/ultimate.json
```

### Ksign

1. Open Ksign and go to **Sources**.
2. Tap **+** or **Add Source**.
3. Paste the URL above and confirm.
4. Open the source to browse its apps and choose one to install.

### Feather

1. Open Feather and go to **Sources**.
2. Tap **+** and choose **Add Source**.
3. Paste the URL above and confirm.
4. Open the added source to browse and install apps.

Labels may vary slightly between app versions. Use the same repo URL in both apps.

## About this source

[`ultimate.json`](ultimate.json) combines app entries from the HTTPS sources
listed in [`sources.txt`](sources.txt). Every app entry from a successfully
fetched source is retained, including entries with duplicate
`bundleIdentifier` values. That preserves the source listings, but duplicate
apps may appear in Ksign or Feather. [`app-sources.json`](app-sources.json)
shows each bundle identifier's primary source and other locations where it was
found.

The app count is the number of catalog entries, not a guarantee that every IPA
can currently be downloaded or installed. This repo does not test each IPA URL,
check device/iOS compatibility, or verify signing status. Availability depends
on the original host and app; some links may be stale or restricted.

The GitHub Action updates the repo weekly and can also be run manually. Apps
from successfully fetched sources are included even if some other sources are
unavailable or invalid. Fetch results are recorded in
[`source-status.json`](source-status.json); `complete: false` means at least
one source failed during the latest run. Sources without an AltStore-compatible
`apps` array are tracked, but do not contribute app entries to the merged repo.
