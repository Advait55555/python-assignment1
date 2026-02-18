#Part-A

annual_salary = float(input('Whats your annual salary? \n'))
portion_saved = float(input('What portion would you like to save (as a decimal)? \n'))
total_cost = float(input('What is the total cost of your dream house? \n'))

downpercent = 0.25
down_payment = total_cost * downpercent      
monthly_salary = annual_salary / 12                     
monthly_savings = monthly_salary * portion_saved       
total_months = down_payment / monthly_savings        

print('The months required to pay enough money for the down payment is: ',total_months)

#Part-B

annual_salary = float(input('Whats your annual salary? \n'))
portion_saved = float(input('What portion would you like to save (as a decimal)? \n'))
total_cost = float(input('What is the total cost of your dream house? \n'))
annual_increase = float(input("Enter the annual increase every 6 months:"))

downpercent = 0.25
r = 0.04
current_savings = 0

required_deposit = total_cost * downpercent
monthly_salary = annual_salary / 12
monthly_savings = portion_saved * monthly_salary

total_months = 0
while current_savings < required_deposit:
    current_savings += monthly_savings + current_savings * r / 12 
    total_months += 1
    if total_months % 6 == 0:
        annual_salary = annual_salary + (annual_salary * annual_increase)
        monthly_salary = annual_salary / 12
        monthly_savings = portion_saved * monthly_salary
print("Months to save :",total_months)

#question 3
starting_salary = float(input("Enter the starting salary: "))
total_cost = float(input("Enter the cost of your dream home: "))
annual_increase = float(input("Enter the semi annual raise, as a decimal: "))

portion_down_payment = 0.25
annual_return = 0.04
months = 36
epsilon = 100

down_payment = total_cost * portion_down_payment

def calculate_savings(rate):
    savings = 0
    annual_salary = starting_salary
    monthly_salary = annual_salary / 12

    for month in range(1, months + 1):
        savings += savings * (annual_return / 12)
        savings += monthly_salary * rate
        if month % 6 == 0:
            annual_salary += annual_salary * annual_increase
            monthly_salary = annual_salary / 12

    return savings

if calculate_savings(1.0) < down_payment:
    print("It is not possible to pay the down payment in three years.")
else:
    low = 0
    high = 1
    steps = 0

    while True:
        steps += 1
        mid = (low + high) / 2
        savings = calculate_savings(mid)

        if abs(savings - down_payment) <= epsilon:
            best_rate = mid
            break
        elif savings < down_payment:
            low = mid
        else:
            high = mid

    print("Best savings rate:", round(best_rate, 4))
    print("Steps in bisection search:", steps)

    