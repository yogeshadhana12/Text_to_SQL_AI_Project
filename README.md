# Text_to_SQL_AI_Project

This project presents an intelligent Natural Language to SQL (Text-to-SQL) system that enables users to query relational databases using natural language instead of writing SQL manually. The system integrates Large Language Models (LLMs), FAISS-based semantic retrieval, and MySQL database execution to translate user questions into accurate SQL queries.

The goal of the project is to design a retrieval-augmented Text-to-SQL architecture capable of improving SQL generation accuracy through contextual example retrieval.

The system allows users to input questions such as:

“Find the top five states by total customers.”

and automatically generates the SQL query:

<>SQL
SELECT customer_state, COUNT(customer_id) 
FROM customers 
GROUP BY customer_state 
ORDER BY COUNT(customer_id) DESC LIMIT 5;
<>SQL

The generated SQL is executed on the database, and results are displayed through an interactive dashboard interface.


# Key Features

• Natural Language to SQL conversion
• Retrieval Augmented Generation using FAISS
• Gemini LLM integration for SQL generation
• MySQL database execution
• Interactive dashboard for querying and visualization
• Automatic schema detection from database
• Few-shot prompting using NL-SQL dataset
• Optimized prompt engineering for improved accuracy


# System Architecture

The system follows a Retrieval Augmented Generation (RAG) architecture.

User Query
   │
   ▼
Natural Language Input
   │
   ▼
FAISS Vector Search
(Retrieve Similar NL-SQL Examples)
   │
   ▼
Prompt Construction
   │
   ▼
Gemini LLM
(SQL Generation)
   │
   ▼
SQL Query Execution
(MySQL Database)
   │
   ▼
Results Display
(Dashboard)

Architecture Components

| Component    | Description                   |
| ------------ | ----------------------------- |
| Dataset      | NL-SQL question query dataset |
| Vector Store | FAISS similarity search       |
| LLM          | Google Gemini                 |
| Database     | MySQL                         |
| Backend      | Python                        |
| Dashboard    | Streamlit / Web Interface     |


# Project Structure

NL2SQL-LLM-FAISS
│
├── dataset
│   ├── ques_and_sql_query_pairs_for_training_model.json
│   ├── nl_sql_220.csv
│
├── database
│   ├── mysql_schema.sql
│
├── faiss_index
│   ├── index.faiss
│
├── model
│   ├── embedding_model.py
│   ├── faiss_retrieval.py
│
├── prompt_engineering
│   ├── prompt_builder.py
│
├── llm_integration
│   ├── gemini_sql_generator.py
│
├── dashboard
│   ├── app.py
│
├── utils
│   ├── database_connection.py
│
└── README.md


# FAISS Retrieval System

FAISS (Facebook AI Similarity Search) is used to retrieve semantically similar NL-SQL examples.

Steps:

Convert questions into embeddings

Store embeddings in FAISS vector index

Perform similarity search

Retrieve top-k relevant examples

Use examples in LLM prompt

Example retrieval code:

examples = ""

for item in data[:220]:
    examples += f"""
Question: {item['question']}
SQL: {item['sql']}
Level: {item['level']}
"""


# Prompt Engineering Strategy

Prompt engineering plays a critical role in improving SQL generation accuracy.

The prompt includes:

• Database schema
• Retrieved examples
• User query

Example prompt format:

You are an expert SQL generator.

Database Schema:
Tables: customers(id, name, city)

Examples:
Question: Show all customers
SQL: SELECT * FROM customers

User Question:
List customers from Delhi

Generate only SQL query.


# Dashboard Interface

The dashboard allows users to interact with the system.

Features:

• Enter natural language queries
• View generated SQL query
• Execute query on database
• Display results in table format

Example query workflow:

User Input → SQL Generation → Database Execution → Result Display


# Technology Used

| Technology | Purpose          |
| ---------- | ---------------- |
| Python     | Core development |
| FAISS      | Vector search    |
| Gemini LLM | SQL generation   |
| MySQL      | Database         |
| Pandas     | Data processing  |
| Streamlit  | Dashboard        |


# Conclusion

This project demonstrates an effective retrieval-augmented Text-to-SQL system using FAISS and Large Language Models. By retrieving relevant examples from the dataset and integrating them into prompts, the system significantly improves SQL generation accuracy.

The proposed architecture offers a scalable and practical solution for enabling natural language interaction with relational databases, making database querying more accessible to non-technical users.
