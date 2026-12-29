# App and service domain feeds

This folder is for opt-in, per-app feeds containing domains required by an app or service.

Use one Adblock-format `.txt` file per app, with a lowercase, URL-safe name such as `example-app.txt`. Add only domains with a clear connection to that app or service, and document the upstream URL and maintainer in the feed header.

Available full-service feeds:

- `youtube.txt` blocks YouTube service domains, including video/CDN domains.
- `tiktok.txt` blocks TikTok service domains.
- `instagram.txt` blocks Instagram service domains; it also includes shared Meta/Facebook domains and may affect Facebook.
- `facebook.txt` blocks Facebook service domains.

These feeds are intended to prevent normal access to the named services for clients using this DNS blocker. DNS blocklists can disrupt network features, but cannot uninstall or disable an app on a device.

App feeds are manually maintained by default and are not refreshed by the daily workflow. To deliberately refresh a feed from its configured source, run `python scripts/sync_lists.py --source-id <source-id>` from the repository root. Current IDs: `youtube-full`, `tiktok-full`, `instagram-full`, and `facebook-full`.
