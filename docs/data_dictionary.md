# Data dictionary

The dataset contains one synthetic visitor-level record per row.

| Column | Type | Definition |
|---|---|---|
| visitor_id | string | Unique synthetic visitor identifier |
| event_date | date | Simulated visitor event date |
| channel | category | Acquisition channel |
| campaign | category | Campaign label |
| device | category | Device category |
| variant | category | A/B experiment assignment |
| impressions | integer | Impression indicator; 1 per row |
| clicks | integer | Click indicator; 1 if visitor clicked |
| leads | integer | Lead indicator; requires a click |
| purchases | integer | Purchase indicator; requires a lead |
| ad_cost | decimal | Simulated advertising cost in arbitrary dataset currency units |
| revenue | decimal | Simulated revenue; zero for non-purchases |

## Categories

- Channels: Paid Search, Organic Search, Social Media, Email, Referral
- Devices: Mobile, Desktop, Tablet
- Variants: A, B
- Campaigns: Brand Awareness, Product Demo, Seasonal Offer, Newsletter, Retargeting

## Data limitations

All records, costs, and revenue are synthetic. They do not represent a real company, real advertising account, actual customers, or a production experiment. The dataset uses a simplified visitor-level funnel and does not model repeated visits, attribution windows, refunds, or multi-touch attribution.
