with cte as(
    select lag(num) over() as prev,
    num,
    lead(num) over() as next
    from logs
)select distinct num as ConsecutiveNums
from cte 
where num = prev and num = next;