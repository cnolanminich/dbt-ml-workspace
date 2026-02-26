select
    c.customer_id,
    c.first_name,
    c.last_name,
    count(o.order_id) as num_orders,
    round(avg(o.amount), 2) as avg_order_amount,
    round(sum(o.amount), 2) as total_spend,
    cast(current_date - c.signup_date as integer) as days_as_customer
from {{ ref('stg_customers') }} c
left join {{ ref('stg_orders') }} o
    on c.customer_id = o.customer_id
group by c.customer_id, c.first_name, c.last_name, c.signup_date
