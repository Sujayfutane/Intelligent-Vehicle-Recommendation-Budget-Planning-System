from modules.budget_analyzer import (
    analyze_budget,
    calculate_down_payment,
    calculate_loan_amount,
    calculate_emi,
    calculate_ownership_cost
)

vehicle_price = 800000

customer_budget = 1000000

print("\nDRIVEWISE AI - BUDGET ANALYSIS")

result = analyze_budget(
    vehicle_price,
    customer_budget
)

print("\nBudget Analysis:")

for key, value in result.items():

    print(key, ":", value)


down_payment = calculate_down_payment(
    vehicle_price,
    20
)

loan = calculate_loan_amount(
    vehicle_price,
    down_payment
)

emi = calculate_emi(
    loan,
    9,
    5
)

print("\nDown Payment:", down_payment)

print("Loan Amount:", loan)

print("Monthly EMI:", emi)


ownership = calculate_ownership_cost(
    vehicle_price,
    10000,
    20000,
    12000,
    5
)

print("\nOwnership Analysis:")

for key, value in ownership.items():

    print(key, ":", value)