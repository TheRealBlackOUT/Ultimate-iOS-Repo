# JustARandom-Repo

An all-in-one AltStore-compatible app source.

The generated source is [`ultimate.json`](ultimate.json). It merges app entries
from the HTTPS endpoints in [`sources.txt`](sources.txt), keeping the first
entry for each `bundleIdentifier`. [`app-sources.json`](app-sources.json) maps
each included app to its winning source and lists duplicate sources.

The **Update ultimate repo** workflow runs weekly or on demand. It publishes
the generated files only when every source returns valid JSON; failures and
partial results are reported in `source-status.json` and attached to the run as
an artifact. Sources that return valid JSON without an `apps` array are fetched
and reported, but do not contribute apps to the merged source.

The original URL list contained `https://alt.crystall1ne.devhttps://unlock.ipsv.eu.org/repo.json`
without a separator. It is represented as two separate entries in `sources.txt`;
the workflow will report if either endpoint is not a JSON source.
