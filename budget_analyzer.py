# =====================================================
# DRIVEWISE AI - BUDGET ANALYZER
# =====================================================

def analyze_budget(vehicle_price, customer_budget):

    if customer_budget <= 0:

        raise ValueError(
            "Customer budget must be greater than zero."
        )

    remaining_budget = (
        customer_budget - vehicle_price
    )

    budget_utilization = (
        vehicle_price / customer_budget
    ) * 100

    affordable = vehicle_price <= customer_budget

    return {

        "vehicle_price": vehicle_price,

        "customer_budget": customer_budget,

        "remaining_budget": remaining_budget,

        "budget_utilization": round(
            budget_utilization, 2
        ),

        "affordable": affordable,

        "status": (
            "Within Budget"
            if affordable
            else "Over Budget"
        )

    }


# =====================================================
# DOWN PAYMENT CALCULATOR
# =====================================================

def calculate_down_payment(
    vehicle_price,
    percentage=20
):

    if vehicle_price < 0 or not 0 <= percentage <= 100:

        raise ValueError("Invalid price or percentage.")

    return vehicle_price * percentage / 100


# =====================================================
# LOAN AMOUNT CALCULATOR
# =====================================================

def calculate_loan_amount(
    vehicle_price,
    down_payment
):

    if vehicle_price < 0 or not 0 <= down_payment <= vehicle_price:

        raise ValueError("Invalid vehicle price or down payment.")

    return vehicle_price - down_payment


# =====================================================
# EMI CALCULATOR
# =====================================================

def calculate_emi(
    loan_amount,
    annual_interest_rate,
    tenure_years
):

    if loan_amount < 0:

        raise ValueError("Loan amount cannot be negative.")

    if annual_interest_rate < 0 or tenure_years <= 0:

        raise ValueError("Invalid interest rate or tenure.")

    monthly_rate = (
        annual_interest_rate / 12 / 100
    )

    months = tenure_years * 12

    if monthly_rate == 0:

        return loan_amount / months

    emi = (

        loan_amount
        * monthly_rate
        * (1 + monthly_rate) ** months

    ) / (

        (1 + monthly_rate) ** months - 1

    )

    return round(emi, 2)


# =====================================================
# TOTAL OWNERSHIP ESTIMATE
# =====================================================

def calculate_ownership_cost(
    vehicle_price,
    annual_maintenance,
    annual_fuel_cost,
    insurance_cost,
    years=5
):

    if years <= 0:

        raise ValueError("Years must be positive.")

    maintenance = annual_maintenance * years

    fuel = annual_fuel_cost * years

    insurance = insurance_cost * years

    total_cost = (
        vehicle_price
        + maintenance
        + fuel
        + insurance
    )

    return {

        "vehicle_price": vehicle_price,

        "maintenance_cost": maintenance,

        "fuel_cost": fuel,

        "insurance_cost": insurance,

        "total_ownership_cost": total_cost,

        "ownership_period": years

    }