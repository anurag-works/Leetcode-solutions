# Write your MySQL query statement below
with cte as(select person_name,weight,sum(weight) over(order by turn)
as total_weight,turn from queue)
    select person_name
    from cte
    where total_weight <= 1000
    order by total_weight desc
    limit 1;

    -- "I first calculate the cumulative weight of people in the queue using the SUM window function, ordered by turn. This helps me track the total weight after each person boards the bus. Then I filter out people whose cumulative weight exceeds the given limit. Finally, I sort the remaining people by cumulative weight in descending order and use LIMIT 1 to get the last person who can fit on the bus. 