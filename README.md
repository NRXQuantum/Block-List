# NRXQuantum Block List

An automatically updated mirror of selected HaGeZi DNS blocklists for ad and DNS blocking. The feeds use Adblock format and can be used with Pi-hole and AdGuard Home.

## Quick start

Add the `raw.githubusercontent.com` URL for each list you want to use to your DNS blocker. The 17 standard feeds are listed below; the YouTube full-service feed is listed separately under [Per-app lists](#per-app-lists). Add feeds individually; overlapping rules are expected.

Example: `https://raw.githubusercontent.com/NRXQuantum/Block-List/main/lists/ultimate.txt`

## Lists

| Category | File | Notes |
|---|---|---|
| Ads and trackers | [`ultimate.txt`](lists/ultimate.txt) | Most aggressive main list; may break apps and websites |
| Ads and trackers | [`popupads.txt`](lists/popupads.txt) | Pop-up ads |
| Adult content | [`nsfw.txt`](lists/nsfw.txt) | Adult content domains |
| Gambling | [`gambling.txt`](lists/gambling.txt) | Full list; large |
| SafeSearch | [`nosafesearch.txt`](lists/nosafesearch.txt) | Search sites that do not support SafeSearch |
| Telemetry | [`native.winoffice.txt`](lists/native.winoffice.txt) | Microsoft, Windows, and Office |
| Telemetry | [`native.apple.txt`](lists/native.apple.txt) | Apple |
| Telemetry | [`native.samsung.txt`](lists/native.samsung.txt) | Samsung |
| Telemetry | [`native.amazon.txt`](lists/native.amazon.txt) | Amazon |
| Telemetry | [`native.xiaomi.txt`](lists/native.xiaomi.txt) | Xiaomi |
| Telemetry | [`native.oppo-realme.txt`](lists/native.oppo-realme.txt) | OPPO and Realme |
| Telemetry | [`native.vivo.txt`](lists/native.vivo.txt) | Vivo |
| Telemetry | [`native.huawei.txt`](lists/native.huawei.txt) | Huawei |
| Malware and phishing | [`tif.medium.txt`](lists/tif.medium.txt) | Medium-sized Threat Intelligence Feeds list |
| Scam | [`fake.txt`](lists/fake.txt) | Fake shops, streaming sites, and subscription traps |
| Dynamic DNS | [`dyndns.txt`](lists/dyndns.txt) | Abused Dynamic DNS; skip if you use a personal DDNS service |
| DNS bypass | [`doh-vpn-proxy-bypass.txt`](lists/doh-vpn-proxy-bypass.txt) | DoH, VPN, and proxy domains; not sufficient on its own |

The complete source URLs, disabled alternatives, and original priority notes are in [`blocklist-sources.txt`](blocklist-sources.txt). The machine-readable catalog is [`sources.json`](sources.json).

## Per-app lists

Two opt-in folders are ready for app-specific feeds:

- [`lists/apps/`](lists/apps/README.md) for domains needed by an app or service. DNS blocking can disrupt an app's network features, but it does not uninstall or disable the app on a device.
- [`lists/app-trackers/`](lists/app-trackers/README.md) for an app's known advertising, analytics, and tracking domains. Some app features may still be affected.

The full-service feeds currently available are [`youtube.txt`](lists/apps/youtube.txt), [`tiktok.txt`](lists/apps/tiktok.txt), [`instagram.txt`](lists/apps/instagram.txt), and [`facebook.txt`](lists/apps/facebook.txt). They are designed to block each service, including app functionality, rather than only trackers. The Instagram feed also contains shared Meta/Facebook domains and may affect Facebook. Tracker-only feeds remain unpopulated until selected.

## Automatic updates

The workflow in `.github/workflows/sync-lists.yml` downloads and validates enabled feeds marked for automatic updates every day at 11:17 UTC. Manually maintained per-app feeds are left untouched. You can start the workflow with **Actions → Sync blocklists → Run workflow**. Only changed files are committed. If a feed cannot be downloaded or validated, the workflow fails and does not commit a partial update.

Before the first workflow run, enable **Settings → Actions → General → Workflow permissions → Read and write permissions**. Actions must be enabled for pushes to `main`. The workflow uses GitHub-hosted runners and Python's standard library; it does not require third-party actions beyond GitHub's checkout and Python setup actions.

## Customize the feeds

1. Add or remove entries in `sources.json`, or change their `enabled` value. Each enabled entry must use a unique output filename.
2. Keep `blocklist-sources.txt` and the README table in sync for readers.
3. Commit and push your changes, then run **Sync blocklists** from the Actions tab.

Per-app feeds are manually maintained by default. To deliberately refresh one from its configured source, run `python scripts/sync_lists.py --source-id youtube-full`. The workflow does not run this command.

Optional, higher-risk feeds are disabled by default. `gambling.txt` and `tif.medium.txt` are large, so consider your device's memory and capacity. Do not use the Pro or Pro++ alternatives together with `ultimate.txt`.

## Credits and license

The blocklist data is created and maintained by [HaGeZi](https://github.com/hagezi), and mirrored from [HaGeZi DNS Blocklists](https://github.com/hagezi/dns-blocklists). The optional newly registered domain feed is from [HaGeZi NRD](https://github.com/hagezi/nrd). The mirrored HaGeZi lists are published under GPL-3.0; a copy is included at [`licenses/GPL-3.0.txt`](licenses/GPL-3.0.txt). The original feed headers retain their attribution and license links.

See [`ATTRIBUTION.md`](ATTRIBUTION.md) for source-by-source credit and license scope. HaGeZi notes that some upstream inputs may carry separate terms; the GPL license for the published lists does not grant rights in those inputs. Report feed issues or incorrect blocks to the relevant upstream project.
