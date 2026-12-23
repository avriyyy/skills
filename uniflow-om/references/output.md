# Deliver the outlook

Lead with one side and its status. Use a sentence to describe the expected path, where price must react and by when. Keep the live reference separate from the proposed entry. Include the venue, market type, symbol, execution frame, data source and UTC timestamp. Report the higher frame separately. Preserve decimals and distinguish a conditional plan from a completed action.

Use the actual **final** image block from `chart_screenshot`. Send it via the host's image attachment mechanism. If the host requires a file, save the original image bytes using their actual MIME extension to a unique local output path, then embed that image. Check the image opens. Never send base64 text, invent a file path, share it publicly or pass off the baseline as annotated. Include the OpenMarket workspace link if returned. Flag a temporary workspace and its expiry.

## Automatic screen

Lead with the selected pair, execution timeframe and decision. Include the UTC scan time and counts of returned listings, markets with complete metrics and finalists checked. Mention partial coverage. Give up to three concise candidate rows with direction, 15M momentum, closed relative volume, proposed interval and the decisive reason to select or reject. Explain when another interval beats 15M. Mark missing or short history. Avoid reporting heuristic ranks as probabilities. Include the full plan, chart and notification status only for the final selection.

For a screen with no candidates there is no chart to create. Report WAIT for no suitable opportunity, BLOCKED for unusable data. For a reliable watch candidate without a valid setup, show its watch levels and the condition for another review. Never arm a shortlist.

## Conditional plan or projection

When only the entry trigger remains, label it conditional and give the exact trigger. If the break itself remains hypothetical, label it a projection, include both the break and retest rules, and report the entry alert as inactive. Both include an entry range, SL, TP1 and TP2, worst-fill RR, expiration, cancellation and a native chart. Keep the full summary in chat. Never add a floating plan card to the chart. A missed trigger means no entry. Avoid presenting two opposing calls.

Use this compact structure. Replace the sample values and evidence. The synthetic example is for formatting only. Never send its values to a service.

> **TESTUSDT.P · Binance Perp · 15M · LONG bersyarat**
>
> Harga 101 USDT · 14:02 UTC · OpenMarket · konteks 1H naik
>
> *Embed the checked screenshot and link here.*
>
> - **Entry 99-100** hanya jika candle 15M menutup kembali di atas 100 lalu retest bertahan.
> - **SL 98** di bawah swing low. Batal bila 98 tercapai sebelum entry.
> - **TP1 102** · 50% · RR 1:1
> - **TP2 104** · 50% · RR 1:2
> - **Gabungan 1:1,5** jika keduanya tercapai. Acuan 100, sebelum biaya.
> - Tinjau ulang pukul 14:45 UTC. Jangan kejar harga jika retest terlewat.
>
> - **Alasan** · Struktur 1H naik. Sweep di support disusul reclaim. CVD tiga candle tertutup menguat. Resistensi 102 bisa menahan kenaikan.
> - **Alert entry** · Turun ke 100, aktif di OpenMarket hingga 14:45 UTC. Tidak ada order yang dikirim.

Verify the entry alert status before reporting it. If price is already inside, state that directly. Give exact dated timestamps when crossing days. State the basis of costs, source limits and any missing tick check. The position box displays gross RR to TP2. Report adjusted figures separately if modeled costs apply. The combined RR assumes both targets fill. Never imply a return forecast. Avoid long indicator lists, unsupported probabilities or leverage advice.

## Other outcomes

- **WAIT** only if no defensible future entry survives. Explain what invalidates the best candidate beyond a poor immediate fill. Include a verified watch-level screenshot and an exact condition for reconsideration. No invented position, exit levels or alerts.
- **BLOCKED** when the connection, market or data cannot be verified. Name the missing evidence and one recovery step. Avoid numeric plans based on stale or mismatched data.
- **Partial delivery** when the analysis passed but an image, write or notification failed. Clearly separate verified analysis from missing artifacts. Include the OpenMarket link when available, the precise failure and any confirmed changes. Do not claim a screenshot or alerts were delivered when they were not.
