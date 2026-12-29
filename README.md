# NRXQuantum Block List

বিভিন্ন DNS/ad-blocking ব্যবহারের জন্য বাছাই করা HaGeZi লিস্টের স্বয়ংক্রিয়ভাবে আপডেট হওয়া মিরর। তালিকাগুলো Adblock ফরম্যাটে; Pi-hole ও AdGuard Home-এ ব্যবহার করা যায়।

## দ্রুত ব্যবহার

আপনার DNS blocker-এ প্রয়োজনীয় লিস্টের `raw.githubusercontent.com` লিংক যোগ করুন। সব ১৭টি চালু লিস্টের নাম, উদ্দেশ্য ও লিংক [তালিকায়](#লিস্ট) আছে। একসাথে সব ব্যবহার করতে চাইলে একে একে যোগ করুন; বড় লিস্ট একাধিকবার মিলতে পারে।

উদাহরণ: `https://raw.githubusercontent.com/NRXQuantum/Block-List/main/lists/ultimate.txt`

## লিস্ট

| বিভাগ | ফাইল | ব্যবহার |
|---|---|---|
| Ads + trackers | [`ultimate.txt`](lists/ultimate.txt) | সবচেয়ে কড়া মূল লিস্ট; অ্যাপ/সাইট ভাঙতে পারে |
| Ads + trackers | [`popupads.txt`](lists/popupads.txt) | পপ-আপ বিজ্ঞাপন |
| Adult / NSFW | [`nsfw.txt`](lists/nsfw.txt) | প্রাপ্তবয়স্ক কনটেন্ট |
| Gambling | [`gambling.txt`](lists/gambling.txt) | পূর্ণ তালিকা; বড় |
| SafeSearch | [`nosafesearch.txt`](lists/nosafesearch.txt) | SafeSearch সমর্থন করে না এমন সার্চ সাইট |
| Telemetry | [`native.winoffice.txt`](lists/native.winoffice.txt) | Microsoft / Windows / Office |
| Telemetry | [`native.apple.txt`](lists/native.apple.txt) | Apple |
| Telemetry | [`native.samsung.txt`](lists/native.samsung.txt) | Samsung |
| Telemetry | [`native.amazon.txt`](lists/native.amazon.txt) | Amazon |
| Telemetry | [`native.xiaomi.txt`](lists/native.xiaomi.txt) | Xiaomi |
| Telemetry | [`native.oppo-realme.txt`](lists/native.oppo-realme.txt) | OPPO / Realme |
| Telemetry | [`native.vivo.txt`](lists/native.vivo.txt) | Vivo |
| Telemetry | [`native.huawei.txt`](lists/native.huawei.txt) | Huawei |
| Malware / phishing | [`tif.medium.txt`](lists/tif.medium.txt) | মাঝারি আকারের Threat Intelligence Feeds |
| Scam | [`fake.txt`](lists/fake.txt) | ভুয়া দোকান, স্ট্রিমিং ও সাবস্ক্রিপশন প্রতারণা |
| Dynamic DNS | [`dyndns.txt`](lists/dyndns.txt) | অপব্যবহৃত Dynamic DNS; নিজের DDNS ব্যবহার করলে বাদ দিন |
| DoH / VPN / proxy | [`doh-vpn-proxy-bypass.txt`](lists/doh-vpn-proxy-bypass.txt) | DNS bypass-এর ডোমেইন; একা যথেষ্ট নয় |

বন্ধ রাখা ঐচ্ছিক সোর্স, অগ্রাধিকার এবং পূর্ণ upstream URL [`blocklist-sources.txt`](blocklist-sources.txt)-এ আছে। স্বয়ংক্রিয় কাজের জন্য একই তথ্য [`sources.json`](sources.json)-এ আছে।

## স্বয়ংক্রিয় আপডেট

`.github/workflows/sync-lists.yml` প্রতিদিন 11:17 UTC-তে upstream থেকে সব সক্রিয় ফাইল নেয়; GitHub Actions-এর **Run workflow** দিয়েও হাতে চালানো যায়। নতুন upstream কপি বৈধ হলে কেবল বদলে যাওয়া ফাইলগুলো কমিট হয়। কোনো সোর্স নামানো বা যাচাই করা না গেলে workflow ব্যর্থ হয়, পুরোনো ফাইল অক্ষত থাকে।

প্রথমবার workflow চালানোর আগে GitHub repository settings-এ **Actions → General → Workflow permissions → Read and write permissions** সক্রিয় করুন। `main`-এ push হলে Actions চলতে হবে। Workflow-টি তৃতীয় পক্ষের অ্যাকশন ছাড়া GitHub-hosted runner ও Python standard library ব্যবহার করে।

## নিজের পছন্দমতো পরিবর্তন

1. `sources.json`-এ সোর্স যোগ/বাদ দিন বা `enabled` বদলান। প্রতিটি সক্রিয় সোর্সের `file` আলাদা হতে হবে।
2. মানুষের পড়ার জন্য `blocklist-sources.txt` এবং README-এর টেবিল মিলিয়ে আপডেট করুন।
3. commit করে push দিন, তারপর **Sync blocklists → Run workflow** চালান।

ঐচ্ছিক ও উচ্চ-ঝুঁকির লিস্টগুলো ডিফল্টে বন্ধ। `gambling.txt` এবং `tif.medium.txt` বড়, তাই ডিভাইসের মেমরি/ক্ষমতা বিবেচনা করুন। `ultimate.txt`-এর সঙ্গে Pro/Pro++ একসাথে যোগ করবেন না।

## উৎস ও লাইসেন্স

লিস্টের ডেটা [HaGeZi/dns-blocklists](https://github.com/hagezi/dns-blocklists) থেকে আসে; তাদের upstream লাইসেন্স GPL-3.0। এই রিপোতে সোর্স URL ও ব্যবস্থাপনা স্ক্রিপ্ট আছে এবং ডাউনলোড করা upstream কনটেন্ট তার নিজস্ব উৎস/লাইসেন্স অনুযায়ী থাকে। কোনো সমস্যা বা ভুল ব্লকের ক্ষেত্রে সংশ্লিষ্ট upstream-এ জানান।
