with cte as(
    select e.name as emp,e.salary,e.departmentId,d.id,d.name 
    from employee e
    left join 
    department d
    on e.departmentId = d.id
),high_earners as(
    select *,dense_rank() over(PARTITION BY departmentId order by salary desc)
    as rnk
    from cte
)select name AS Department,emp as Employee, salary AS Salary
from high_earners 
where rnk <= 3;