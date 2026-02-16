import mysql.connector
from contextlib import contextmanager
from backend.logging_setup import setup_logger

logger = setup_logger('db_helper')

@contextmanager
def get_db_cursor(commit=False):
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="expense_manager"
    )

    if not connection.is_connected():
        print("Connection failed")

    cursor = connection.cursor(dictionary=True)
    yield cursor

    if commit:
        connection.commit()
        print("Transaction commited")
    cursor.close()
    connection.close()

def get_all_expenses():
    with get_db_cursor() as cursor:
        cursor.execute("select * from expenses")
        expenses = cursor.fetchall()
        for expense in expenses:
            print(expense)

def fetch_expenses_for_date(date):
    logger.info(f"Fetching expenses for date {date}")
    with get_db_cursor() as cursor:
        cursor.execute("select * from expenses where expense_date = %s",(format(date),))
        expenses = cursor.fetchall()
        return expenses

def insert_expense(date, amount, category, notes):
    logger.info(f"Inserting expense for date {date} and category {category} with notes {notes}")
    try:
        with get_db_cursor(True) as cursor:
            cursor.execute("INSERT INTO expenses (expense_date, amount, category, notes) values (%s,%s,%s,%s)",(date,amount,category,notes))
            logger.info("Inserted expense")
            return True
    except Exception as e:
        logger.error("Excpetion occurred while inserting" , e, exc_info=True)
        return False

def delete_expense(expense_date):
    logger.info(f"Deleting expense for date {expense_date}")
    try:
        with get_db_cursor(True) as cursor:
            cursor.execute("DELETE FROM EXPENSES WHERE expense_date = %s",(format(expense_date),))
            logger.info("expenses deleted")
            return True
    except Exception as e:
        logger.error("Excpetion occurred while deleting" , e, exc_info=True)
        return False

def fetch_expense_summary(start_date,end_date):
    logger.info(f"Fetching expense summary for date {start_date} and date {end_date}")
    with get_db_cursor() as cursor:
        cursor.execute(
            '''SELECT category, sum(amount) as total FROM expenses WHERE expense_date BETWEEN %s AND %s GROUP BY category'''
        , (start_date, end_date))
        data = cursor.fetchall()
        return data

def fetch_all_expense_summary_by_month():
    logger.info(f"Fetching all expense summary by months")
    with get_db_cursor() as cursor:
        cursor.execute('''
        SELECT 
        DATE_FORMAT(expense_date, '%M %Y') AS month,
        SUM(amount) AS total FROM expenses
        GROUP BY DATE_FORMAT(expense_date, '%M %Y')
        ORDER BY MIN(expense_date) ASC;
        ''')
        data = cursor.fetchall()
        return data