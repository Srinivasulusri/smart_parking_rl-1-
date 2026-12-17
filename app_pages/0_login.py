# app_pages/0_login.py
import streamlit as st

def page(goto, ASSETS):
    st.title("Login")
    if st.session_state.get("user"):
        st.success(f"Logged in as {st.session_state['user']}")
        if st.button("Logout"):
            del st.session_state["user"]
            st.experimental_rerun()
        if st.button("Go to Admin"):
            goto("admin")
        return

    user = st.text_input("Username")
    pwd = st.text_input("Password", type="password")
    if st.button("Login"):
        # demo credentials
        if user == "admin" and pwd == "admin123":
            st.session_state["user"] = user
            st.success("Logged in")
            goto("admin")
        else:
            st.error("Invalid credentials")
