import streamlit as st
import google.generativeai as gen
gen.configure(api_key = "AIzaSyBthI4WnE7RIYavddOBMz9MeQc3Xulv6bE")
model = gen.GenerativeModel("gemini-2.5-flash")
prompt = st.text_input("Answer any questions asked by the user")
if st.button("Submit"):
    res = model.generate_content(prompt+"imagine you are blog writter you need write a blog based on the user input tittle,headings and tone control")
    st.write(res.text)