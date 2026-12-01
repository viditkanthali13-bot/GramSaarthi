from app.schemas.profit import ProfitRequest, ProfitResponse

def calculate_profit(data: ProfitRequest) -> ProfitResponse:
    before_emi = data.monthly_income - data.monthly_expense
    remaining = before_emi - data.monthly_emi

    return ProfitResponse(
        monthly_income=round(data.monthly_income, 2),
        monthly_expense=round(data.monthly_expense, 2),
        monthly_emi=round(data.monthly_emi, 2),
        monthly_profit_before_emi=round(before_emi, 2),
        remaining_cash_after_emi=round(remaining, 2),
    )
