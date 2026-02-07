"""
Multi Analyst Agents
"""

import os
from groq import Groq
from dotenv import load_dotenv
from rag import retrieve

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def llm(prompt):
    res = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role":"user","content":prompt}]
    )
    return res.choices[0].message.content

def summary_agent():
    context = retrieve("overall summary")
    return llm(f"Summarize this report for CEO:\n{context}")

def risk_agent():
    context = retrieve("risk factors")
    return llm(f"Extract top 5 risks mentioned:\n{context}")

def trend_agent():
    context = retrieve("growth strategy")
    return llm(f"Extract key growth opportunities and trends:\n{context}")

def investment_agent():
    context = retrieve("financial performance revenue profit")
    return llm(f"Should investors invest? Provide thesis:\n{context}")

def qa_agent(question):
    context = retrieve(question)
    return llm(f"Answer based on context:\n{context}\nQuestion:{question}")
