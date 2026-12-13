"""
SQL practice queries

Assume a departments table with these columns:
id, title, is_active

SELECT: choose columns, then the table.
SELECT column1, column2
FROM table_name;

Example: select specific columns.
SELECT id, title
FROM departments;

Select every column with *.
SELECT *
FROM departments;

WHERE: filter rows by a condition.
SELECT id, title
FROM departments
WHERE is_active = 1;

Combine conditions with AND or OR.
SELECT id, title
FROM departments
WHERE is_active = 1 AND title = 'Biology';

SELECT id, title
FROM departments
WHERE title = 'Biology' OR title = 'History';

LIKE: find text matching a pattern. I% means text starting with I.
SELECT id, title
FROM departments
WHERE title LIKE 'I%';

ORDER BY: sort the matching rows.
SELECT id, title
FROM departments
WHERE is_active = 1
ORDER BY title ASC;

UPDATE: table, columns to change, then WHERE to choose rows.
UPDATE departments
SET title = 'Computer Science'
WHERE id = 2;

DELETE: table, then WHERE to choose rows to remove.
DELETE FROM departments
WHERE id = 3;

Query clause order:
SELECT columns
FROM table_name
WHERE condition
ORDER BY column_name ASC;

Always check the WHERE condition before running UPDATE or DELETE.
Without WHERE, every row in the table can be changed or deleted.
"""
