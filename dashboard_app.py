import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import google.generativeai as genai
import plotly.express as px

# -----------------------
# GEMINI API
# -----------------------

API_KEY = "insert your gemini api"

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")

# -----------------------
# DATABASE CONNECTION
# -----------------------

engine = create_engine(
    "mysql+mysqlconnector://root:2002@localhost/ecommerce"
)

# -----------------------
# DATABASE SCHEMA
# -----------------------

schema = """
customers(customer_id, customer_city, customer_state)
orders(order_id, customer_id, order_purchase_timestamp)
order_items(order_id, product_id, seller_id, price)
payments(order_id, payment_type, payment_value)
products(product_id, product_category_name)
sellers(seller_id, seller_city, seller_state)
"""

# -----------------------
# GENERATE SQL
# -----------------------

def generate_sql(question):

    prompt = f"""
You are a MySQL expert.

Database schema:
{schema}

Convert the user question into SQL.

Question:
{question}

Return ONLY SQL query.
"""

    response = model.generate_content(prompt)

    sql = response.text.strip()

    sql = sql.replace("```sql","").replace("```","")

    return sql


# -----------------------
# SQL EXPLANATION
# -----------------------

def explain_sql(sql):

    prompt = f"""
Explain this SQL query in simple terms.

SQL:
{sql}
"""

    response = model.generate_content(prompt)

    return response.text


# -----------------------
# AI CHART SELECTION
# -----------------------

def choose_chart(df):

    if len(df.columns) < 2:
        return None

    if df.shape[0] <= 10:
        return "pie"

    return "bar"


# -----------------------
# STREAMLIT UI
# -----------------------

st.title("AI Text-to-SQL Analytics Dashboard")

question = st.text_input("Ask your database")

if "history" not in st.session_state:
    st.session_state.history = []

if question:

    try:

        sql = generate_sql(question)

        st.subheader("Generated SQL")
        st.code(sql, language="sql")

        df = pd.read_sql(sql, engine)

        st.subheader("Query Result")
        st.dataframe(df)

        # -----------------------
        # DOWNLOAD BUTTON
        # -----------------------

        csv = df.to_csv(index=False)

        st.download_button(
            label="Download Results as CSV",
            data=csv,
            file_name="query_results.csv",
            mime="text/csv"
        )

        # -----------------------
        # SMART CHART
        # -----------------------

        chart_type = choose_chart(df)

        if chart_type:

            st.subheader("Visualization")

            x = df.columns[0]
            y = df.columns[1]

            if chart_type == "bar":

                fig = px.bar(df, x=x, y=y)

            else:

                fig = px.pie(df, names=x, values=y)

            st.plotly_chart(fig)

        # -----------------------
        # SQL EXPLANATION
        # -----------------------

        st.subheader("SQL Explanation")

        explanation = explain_sql(sql)

        st.write(explanation)

        st.session_state.history.append(question)

    except Exception as e:

        st.error(str(e))


# -----------------------
# HISTORY PANEL
# -----------------------

if st.session_state.history:

    st.sidebar.title("Query History")

    for q in st.session_state.history[::-1]:

        st.sidebar.write(q)