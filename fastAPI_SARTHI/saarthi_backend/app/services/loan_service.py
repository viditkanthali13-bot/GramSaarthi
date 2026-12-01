from app.schemas.loan import LoanRequest, LoanResponse

def calculate_loan(data: LoanRequest) -> LoanResponse:
    required = max(data.total_business_cost - data.own_money, 0)

    return LoanResponse(
        total_business_cost=round(data.total_business_cost, 2),
        own_money=round(data.own_money, 2),
        required_loan=round(required, 2),
    )
