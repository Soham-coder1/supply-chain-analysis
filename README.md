# supply-chain-analysis

An operations-analytics project over 180,519 real orders: delivery performance, reorder-risk scoring, fulfillment-market reliability, and RFM customer segmentation. Most DA portfolios only cover customer-facing digital/retail data — this project deliberately goes deep on operations, which is a genuine differentiator for retail, FMCG, logistics, and manufacturing employers.
Analysis walkthrough & key findings
Shipping-mode label ≠ reliability — "First Class" has the highest late-delivery rate (95.3%), not the lowest; "Same Day" is the most reliable (45.7% late) and "Standard Class" the most punctual overall (38.1% late). The label appears to describe a paid service tier with a tight scheduled window, not the carrier's actual on-time performance — a reminder to verify labels against outcomes rather than assume "premium = better."
Geography compounds the problem — the region x shipping-mode heatmap shows late rates for First Class sitting at 90%+ almost everywhere, while Standard Class stays in the 30-40% range across most regions.
Reorder risk — approximated via a replenishment-burden score (avg order quantity x avg lead time) ranked into quartiles, since the dataset has no real stock column.
Fulfillment markets — on-time rate and average profit ratio are broadly similar across markets (~45% on-time, ~0.12 profit ratio), suggesting the late-delivery problem is systemic (shipping-mode/process related) rather than concentrated in one region's fulfillment operation.
RFM segmentation — "Loyal" and "Champions" customers, a minority by headcount, hold the majority of total revenue — a clear prioritization signal for a retention campaign.
