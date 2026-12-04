# NovaRetail E-Commerce Marketing Analytics Dataset

Version 1.0

NovaRetail is a fully synthetic dataset created for teaching digital marketing analytics. It describes 10,000 fictional customers, their historical relationship with a fictional UK e-commerce retailer, a randomly assigned campaign opportunity, website behaviour, purchasing outcomes and 90-day follow-up outcomes.

No record describes a real person, organisation or transaction. Results derived from the dataset demonstrate analytical methods and must not be presented as evidence about actual consumers or markets.

## Files

* `NovaRetail_Dataset_v1.0.csv`: learner-facing dataset with 10,000 rows and 30 variables.
* `NovaRetail_Data_Dictionary_v1.0.xlsx`: variable definitions and analysis guide.
* `LICENSE.txt`: Creative Commons Attribution 4.0 notice.

## Unit of analysis

Each row represents one unique customer and one campaign opportunity during 2025. The file combines pre-treatment customer attributes, a randomly assigned campaign arm, post-treatment engagement, immediate purchasing outcomes and 90-day outcomes.

## Experimental design

Customers are assigned to one of five arms:

1. Control
2. Generic Email
3. Personalised Email
4. Paid Social
5. 10% Discount

The campaign assignment is generated independently of the customer profile variables. Treatment effects differ modestly across customer characteristics so that subgroup and uplift analyses are meaningful. Random variation prevents deterministic or unrealistically perfect prediction. Every completed purchase follows at least one basket addition, while a campaign click remains optional because customers can arrive through non-campaign traffic sources or belong to the control group.

## Intended analyses

The dataset supports conversion funnels, engagement and campaign KPIs, RFM segmentation, channel comparison, conversion classification, order-value regression, repeat-purchase and churn classification, 90-day revenue prediction, explainable AI, controlled campaign comparisons, uplift modelling and expected-profit optimisation.

Useful derived measures include:

* click-through rate = campaign clicks / exposed customers;
* conversion rate = conversions / campaign opportunities;
* cart abandonment = customers with cart additions but no conversion / customers with cart additions;
* incremental conversion = treatment conversion rate - control conversion rate;
* return on advertising spend = attributable revenue / marketing cost;
* return on marketing investment = incremental gross profit / marketing cost.

Researchers must define the prediction moment before choosing predictors. Post-treatment engagement and outcome variables must not be used when they would be unavailable at the intended deployment time.

## Missing values

Blank `satisfaction\\\_score` values are intentional because satisfaction is recorded only when a purchase occurs. Other variables are complete in version 1.0.

## Reproducibility

The generator uses NumPy's random number generator with fixed seed `20260910`. Running the supplied script with the documented package versions should reproduce the logical design. Exact byte-for-byte reproduction can vary if future dependency versions change their random-number or serialisation behaviour; use the published CSV and checksums as the authoritative version 1.0 release.

## Limitations

* The dataset is synthetic and does not estimate real market behaviour.
* The relationships were deliberately constructed for educational analysis.
* Each customer has one campaign opportunity, so raw longitudinal journeys are not represented.
* Simplified costs and margin assumptions do not constitute financial advice.
* Campaign comparisons are valid within the fictional data-generating design only.

## Citation

Until a DOI is assigned, cite the dataset as:

Salem, S. (2026) *NovaRetail E-Commerce Marketing Analytics Dataset* (Version 1.0) \[Data set].

After depositing the release in Zenodo, replace the final part with the permanent DOI and repository URL.

## Licence

This release is licensed under Creative Commons Attribution 4.0 International (CC BY 4.0). Users may share and adapt it for any purpose provided appropriate credit is given, a link to the licence is supplied, and changes are indicated.

Licence: https://creativecommons.org/licenses/by/4.0/

