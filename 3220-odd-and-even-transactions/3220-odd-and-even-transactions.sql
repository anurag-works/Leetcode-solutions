# Write your MySQL query statement below
with cte as(
    select *,case when amount % 2 <> 0 then amount else 0 end as odd_sum,case when amount % 2 = 0 then amount else 0 end as even_sum 
    from transactions
)select transaction_date,sum(odd_sum) as odd_sum,sum(even_sum) as even_sum 
from cte
group by transaction_date
order by transaction_date asc;