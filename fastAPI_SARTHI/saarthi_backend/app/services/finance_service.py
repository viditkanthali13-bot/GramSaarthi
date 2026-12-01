def summary(data):
    surplus=data.monthly_income-data.monthly_expenses
    return {"starting_investment":round(data.starting_investment,2),"monthly_income":round(data.monthly_income,2),"monthly_expenses":round(data.monthly_expenses,2),"monthly_emi":round(data.monthly_emi,2),"surplus_before_emi":round(surplus,2),"remaining_cash_after_emi":round(surplus-data.monthly_emi,2)}
def cash_flow():
    monthly=[{"month":"Jan","income":26000,"expense":21000},{"month":"Feb","income":30000,"expense":22000},{"month":"Mar","income":34000,"expense":23000},{"month":"Apr","income":38000,"expense":24500},{"month":"May","income":42000,"expense":25000},{"month":"Jun","income":45000,"expense":25500}]
    return {"monthly":monthly}
