select e.employee_id,e.name,count(emp.reports_to) as reports_count, round(avg(emp.age)) as average_age from employees e
join employees emp 
on emp.reports_to = e.employee_id
group by e.employee_id,e.name
order by e.employee_id;