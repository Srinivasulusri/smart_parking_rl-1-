# app_pages/1_home.py
import streamlit as st
import os

def page(goto, ASSETS):
    # simple beautiful title
    st.markdown("""
        <div style="text-align:center;padding:30px 0 10px 0;">
            <h1 style="font-family:Segoe UI, Roboto, Arial; font-size:40px; margin:0;">Smart Parking Optimization Using Reinforcement Learning</h1>
            <p style="color:#6b7280; margin:6px 0 0 0;">
                K. Lakshmi Srinivasulu (Reg No: 42110682) &nbsp;•&nbsp; K. Venkata Reddy (Reg No: 42110672)
            </p>
            <p style="color:#94a3b8; margin-top:8px;">Sathyabama Institute of Science and Technology, Chennai</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    c1, c2, c3 = st.columns([2,1,2])
    with c2:
        if st.button("Start Parking System", use_container_width=True):
            goto("vehicle")
