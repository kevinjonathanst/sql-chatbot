from ai import ask_ai
from db import run_query

def get_schema():
    return """
    Table: customers
    Columns:
    - id (INT)
    - name (VARCHAR)
    - email (VARCHAR)
    - total_orders (INT)
    - total_spent (DECIMAL)
    """

def generate_sql(user_question):
    prompt = f"""
    You are a SQL expert. Given this database schema:
    {get_schema()}
    
    Convert this question to a MySQL SQL query:
    "{user_question}"
    
    Rules:
    - Return ONLY the SQL query, nothing else
    - No explanations, no markdown, no backticks
    - Must be valid MySQL syntax
    """
    return ask_ai(prompt)

def explain_results(user_question, sql, results):
    prompt = f"""
    The user asked: "{user_question}"
    We ran this SQL: {sql}
    We got these results: {results}
    
    Explain the results in simple, friendly English.
    Keep it short, 2-3 sentences max.
    """
    return ask_ai(prompt)

def chat(user_question):
    print(f"\n🤔 Question: {user_question}")
    
    # Step 1: AI generates SQL
    sql = generate_sql(user_question)
    print(f"📝 Generated SQL: {sql}")
    
    # Step 2: Run SQL on MySQL
    results = run_query(sql)
    print(f"📊 Raw Results: {results}")
    
    # Step 3: AI explains results
    answer = explain_results(user_question, sql, results)
    print(f"💬 Answer: {answer}")


def chat_response(user_question):
    try:
        sql = generate_sql(user_question)
        results = run_query(sql)
        answer = explain_results(user_question, sql, results)
        return answer
    except Exception as e:
        return f"Sorry I couldn't process that. Try rephrasing your question! (Error: {str(e)})"