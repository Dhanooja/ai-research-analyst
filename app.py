"""
Streamlit Dashboard UI
"""
import streamlit as st
from rag import process_pdf
from graph import app

st.set_page_config(page_title="AI Research Analyst Agent")

st.title("📊 AI Research Analyst Agent System")

uploaded_file = st.file_uploader("Upload Annual Report PDF")

if uploaded_file:
    with st.spinner("Processing document..."):
        process_pdf(uploaded_file)
    st.success("Document processed!")

st.sidebar.header("Analyst Agents")
if st.sidebar.button("Executive Summary"):
    out = app.invoke({"query":"summary"})
    st.write(out["output"])

if st.sidebar.button("Risk Analysis"):
    out = app.invoke({"query":"risk"})
    st.write(out["output"])

if st.sidebar.button("Growth Trends"):
    out = app.invoke({"query":"trend"})
    st.write(out["output"])

if st.sidebar.button("Investment Recommendation"):
    out = app.invoke({"query":"invest"})
    st.write(out["output"])

st.header("Chat with Report")
q = st.text_input("Ask anything about the document")

if st.button("Ask"):
    out = app.invoke({"query": q})
    st.write(out["output"])