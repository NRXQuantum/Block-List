# Attribution and third-party licenses

This repository mirrors blocklists maintained by **HaGeZi**. The upstream list files retain their original titles, descriptions, homepage, license, issue, and disclaimer links in their Adblock headers.

## Sources used by this repository

| Content | Upstream project | License information |
|---|---|---|
| 17 standard feeds in `lists/` | [HaGeZi DNS Blocklists](https://github.com/hagezi/dns-blocklists) | [GPL-3.0](https://github.com/hagezi/dns-blocklists/blob/main/LICENSE); a copy is provided in [`licenses/GPL-3.0.txt`](licenses/GPL-3.0.txt) |
| Optional newly registered domain feed (`nrd7`, disabled by default) | [HaGeZi NRD](https://github.com/hagezi/nrd) | [GPL-3.0](https://github.com/hagezi/nrd/blob/main/LICENSE) |
| YouTube full-service feed (`lists/apps/youtube.txt`) | [Roritharr/youtube-blocklist](https://github.com/Roritharr/youtube-blocklist), maintained by Roritharr | The upstream repository had no license file or explicit license statement when reviewed on 2026-12-29. Credit and source link are included; attribution alone does not grant redistribution permission. |

The feeds are fetched from the URLs recorded in [`sources.json`](sources.json). The HaGeZi files in `lists/` are mirrors of those upstream feeds, not independently authored block data. The YouTube feed is converted from the upstream hosts format to Adblock rules; its generated header names Roritharr and links to the original feed.

## License scope

The GPL-3.0 copy accompanies the redistributed HaGeZi list files. HaGeZi's upstream project notes that some inputs may come from third parties with their own licenses or terms. The upstream GPL does not grant rights in those upstream inputs. Review the relevant source terms before reusing or redistributing material beyond these published feeds.

The original workflow and sync script in this repository are maintained separately from the mirrored feed data. No additional license is asserted here for those original files.
