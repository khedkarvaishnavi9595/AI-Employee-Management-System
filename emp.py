import streamlit as st
import pandas as pd
import openai

df = pd.read_csv("employees.csv")

st.title("AI Employee Management System")

st.dataframe(df)

question = st.text_input("Ask about employees")

if question:

    prompt = f"""
    Here is employee data:
    {df}

    Answer this question:
    {question}
    """

    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role":"user","content":prompt}]
    )

    st.write(response.choices[0].message.content)