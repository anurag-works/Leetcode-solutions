# Write your MySQL query statement below
select name from 
salesperson s
where not exists (
    select o.sales_id from 
    company c
    inner join 
    orders o
    on c.com_id = o.com_id
    where c.name = "RED"
    and o.sales_id = s.sales_id
)