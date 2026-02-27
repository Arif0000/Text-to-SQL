import streamlit as st
import requests

st.set_page_config(page_title="AI Text-to-SQL", layout="wide")

st.title("Enterprise Text-to-SQL AI")
st.markdown("Ask questions about your database in natural language.")

# Backend URL
BACKEND_URL = "http://127.0.0.1:8000/query"

user_question = st.text_input("Enter your question:")

if st.button("Submit"):

    if user_question.strip() == "":
        st.warning("Please enter a question.")
    else:
        with st.spinner("Thinking..."):

            response = requests.post(
                BACKEND_URL,
                json={"question": user_question}
            )

            if response.status_code == 200:
                data = response.json()

                if "error" in data:
                    st.error(data["error"])
                else:
                    st.subheader("Generated SQL")
                    st.code(data["sql"], language="sql")

                    if "plan" in data:
                        st.subheader("Query Plan")
                        st.write(data["plan"])

                    st.subheader("Result")
                    st.dataframe(data["data"])

            else:
                st.error("Backend not responding.")