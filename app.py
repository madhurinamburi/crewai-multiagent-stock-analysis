import streamlit as st
from crew import stock_crew

st.set_page_config(page_title="AI Stock Analyzer")

st.title("AI Stock Market Analysis System")

stock_name = st.text_input("Enter Stock Symbol")

if st.button("Analyze Stock Data"):
    if stock_name:
        try:
            result = stock_crew.kickoff(
                inputs={"stock": stock_name}
            )

            st.write(result)

        except Exception as e:
            st.error(f"Error: {e}")