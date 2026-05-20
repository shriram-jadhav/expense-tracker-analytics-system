INSERT_EXPENSE_QUERY = """
INSERT INTO expenses (amount, category, description, expense_date)
VALUES (%s, %s, %s, %s)
"""

VIEW_EXPENSES_QUERY = """
SELECT * FROM expenses
ORDER BY expense_date DESC
"""

UPDATE_EXPENSE_QUERY = """
UPDATE expenses
SET amount = %s,
    category = %s,
    description = %s,
    expense_date = %s
WHERE id = %s
"""


DELETE_EXPENSE_QUERY = """
DELETE FROM expenses
WHERE id = %s
"""

FETCH_ALL_EXPENSES_QUERY = """
SELECT amount, category, expense_date
FROM expenses
"""

EXPORT_EXPENSES_QUERY = """
SELECT *
FROM expenses
"""