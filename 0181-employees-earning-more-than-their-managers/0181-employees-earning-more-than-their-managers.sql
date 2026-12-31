# Write your MySQL query statement below
select e.name as "Employee"
from Employee a
inner join Employee e where a.id=e.managerId and a.salary<e.salary;