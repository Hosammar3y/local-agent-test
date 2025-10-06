```
# Calculate employee bonuses as 10% of their salary
bonuses = []
for employee in employees:
    bonus = employee.salary * 0.1
    bonuses.append(bonus)

# Print the total pay for each employee, including the bonus
for employee, bonus in zip(employees, bonuses):
    print("{}'s total pay is {}".format(employee.name, employee.salary + bonus))
```