from app.schemas.advisory import AdvisoryRequest, AdvisoryResponse, ChatRequest, ChatResponse
from app.services.loan_service import calculate_loan
from app.services.emi_service import calculate_emi
from app.services.profit_service import calculate_profit
from app.services.risk_service import calculate_risk
from app.services.scheme_service import recommend_schemes
from app.services.ai_service import generate_ai_recommendation, chat_response

def analyze_business(data: AdvisoryRequest):
    loan = calculate_loan(type("LoanData", (), {"total_business_cost": data.total_business_cost, "own_money": data.own_money})())
    emi = calculate_emi(type("EMIData", (), {"loan_amount": loan.required_loan, "interest_rate": data.interest_rate, "loan_period_years": data.loan_period_years, "moratorium_months": data.moratorium_months})()) if loan.required_loan > 0 else None
    monthly_emi = emi.monthly_emi if emi else 0.0
    profit = calculate_profit(type("ProfitData", (), {"monthly_income": data.expected_monthly_income, "monthly_expense": data.monthly_expense, "monthly_emi": monthly_emi})())
    risk = calculate_risk(type("RiskData", (), {"monthly_income": data.expected_monthly_income, "monthly_expense": data.monthly_expense, "monthly_emi": monthly_emi})())
    schemes = recommend_schemes(type("SchemeData", (), {"business_type": data.business_type, "location": data.location, "loan_amount": loan.required_loan})())
    recommendation = generate_ai_recommendation(business_type=data.business_type, location=data.location, required_loan=loan.required_loan, monthly_emi=monthly_emi, monthly_profit=profit.monthly_profit_before_emi, risk_level=risk.risk_level)
    return AdvisoryResponse(
        business_type=data.business_type,
        location=data.location,
        financial_summary={"business_cost": data.total_business_cost, "own_money": data.own_money, "required_loan": loan.required_loan, "monthly_emi": monthly_emi, "monthly_profit": profit.monthly_profit_before_emi, "remaining_cash_after_emi": profit.remaining_cash_after_emi, "moratorium_months": data.moratorium_months},
        risk={"level": risk.risk_level, "reason": risk.reason},
        recommended_schemes=schemes["schemes"],
        ai_recommendation=recommendation,
    )

def generate_advisory(data: AdvisoryRequest): return analyze_business(data)
def chat_with_ai(data: ChatRequest) -> ChatResponse: return ChatResponse(reply=chat_response(data.message))
