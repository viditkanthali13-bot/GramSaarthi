from app.schemas.risk import RiskRequest, RiskResponse

def calculate_risk(data: RiskRequest) -> RiskResponse:
    profit = data.monthly_income - data.monthly_expense
    remaining = profit - data.monthly_emi

    if remaining < 0:
        level = "HIGH"
        reason = "Expected monthly cash flow is not sufficient to cover the estimated EMI."
    elif data.monthly_emi > profit * 0.40:
        level = "MEDIUM"
        reason = "The estimated EMI consumes a relatively large part of expected monthly profit."
    else:
        level = "LOW"
        reason = "Expected monthly cash flow appears sufficient to cover the estimated EMI."

    return RiskResponse(
        risk_level=level,
        monthly_profit_before_emi=round(profit, 2),
        monthly_emi=round(data.monthly_emi, 2),
        remaining_cash_after_emi=round(remaining, 2),
        reason=reason,
    )
