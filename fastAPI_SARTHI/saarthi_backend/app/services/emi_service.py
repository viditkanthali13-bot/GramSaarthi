from app.schemas.emi import EMIRequest, EMIResponse

def calculate_emi(data: EMIRequest) -> EMIResponse:
    principal = data.loan_amount
    months = data.loan_period_years * 12
    monthly_rate = data.interest_rate / 12 / 100
    if monthly_rate == 0:
        emi = principal / months
    else:
        factor = (1 + monthly_rate) ** months
        emi = principal * monthly_rate * factor / (factor - 1)
    total_payment = emi * months
    return EMIResponse(
        loan_amount=round(principal, 2),
        interest_rate=data.interest_rate,
        loan_period_years=data.loan_period_years,
        moratorium_months=data.moratorium_months,
        monthly_emi=round(emi, 2),
        total_payment=round(total_payment, 2),
        total_interest=round(total_payment - principal, 2),
    )
