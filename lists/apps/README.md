# App and service domain feeds

This folder is for opt-in, per-app feeds containing domains required by an app or service.

Use one Adblock-format `.txt` file per app, with a lowercase, URL-safe name such as `example-app.txt`. Add only domains with a clear connection to that app or service, and document the upstream URL and maintainer in the feed header.

`youtube.txt` is the first feed. It blocks YouTube service domains, including video/CDN domains, and will prevent normal YouTube access for clients using this DNS blocker. DNS blocklists can disrupt network features, but cannot uninstall or disable an app on a device.

App feeds are manually maintained by default and are not refreshed by the daily workflow. To deliberately refresh YouTube from its configured source, run `python scripts/sync_lists.py --source-id youtube-full` from the repository root.
