from db import run_query

results = run_query("SELECT * FROM customers")
for row in results:
    print(row)