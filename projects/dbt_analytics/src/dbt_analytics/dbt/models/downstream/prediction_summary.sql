select
    p.customer_id,
    cf.first_name,
    cf.last_name,
    cf.total_spend as actual_total_spend,
    round(p.predicted_total_spend, 2) as predicted_total_spend,
    round(cf.total_spend - p.predicted_total_spend, 2) as prediction_error
from {{ source('dagster', 'linear_regression_predictions') }} p
left join {{ ref('customer_features') }} cf
    on p.customer_id = cf.customer_id
order by abs(cf.total_spend - p.predicted_total_spend) desc
