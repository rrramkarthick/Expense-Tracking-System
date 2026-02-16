from fastapi import FastAPI, HTTPException
from backend import db_helper
from datetime import date
from typing import List
from pydantic import BaseModel


from backend.db_helper import delete_expense


class Expense(BaseModel):
    category : str
    amount : float
    notes : str

class DateRange(BaseModel):
    start_date : date
    end_date : date
app = FastAPI()

@app.get("/expenses", response_model=List[Expense])
def get_expenses(expense_date: date):
    expenses = db_helper.fetch_expenses_for_date(expense_date)
    return expenses

@app.post("/expenses/{expense_date}")
def add_or_update_expense(expense_date: date, expenses: List[Expense]):
    delete_expense(expense_date)

    for expense in expenses:
        db_helper.insert_expense(expense_date, expense.amount, expense.category, expense.notes)
    return {"message" : "Expenses updated successfully"}

@app.post("/analytics")
def get_analytics(date_range : DateRange):
    summary = db_helper.fetch_expense_summary(date_range.start_date, date_range.end_date)
    if summary is None:
        raise HTTPException(status_code=500, detail="Faield to retrieve expense summary data")
    total = sum([row['total'] for row in summary])
    breakdown_dict = {}
    for row in summary:
        percentage = (row['total'] / total) * 100 if total !=0 else 0
        breakdown_dict[row['category']] = { "total" : row['total'], "percentage" : percentage }

    return breakdown_dict

@app.get("/analytics_monthly")
def get_analytics_monthly():
    summary = db_helper.fetch_all_expense_summary_by_month()
    if summary is None:
        raise HTTPException(status_code=500, detail="Failed to retrieve expense summary data")
    return summary