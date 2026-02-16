from backend import db_helper


def test_fetch_expense_for_date():
    expenses = db_helper.fetch_expenses_for_date("2024-08-15")

    assert len(expenses) ==1
    assert expenses[0]['category'] == "Shopping"
    assert expenses[0]['amount'] == 10
    assert expenses[0]['notes'] == "Bought potatoes"
    assert str(expenses[0]['expense_date']) == "2024-08-15"

def test_fetch_expense_for_date_no_data():
    expenses = db_helper.fetch_expenses_for_date("9999-08-15")
    assert len(expenses) == 0

def test_fetch_expense_summary_invalid_date_range():
    summary = db_helper.fetch_expense_summary("9999-08-01", "9999-08-15")
    assert len(summary) == 0

