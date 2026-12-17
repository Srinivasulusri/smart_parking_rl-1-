# app_pages/2_vehicle.py
import streamlit as st
from PIL import Image
import os

def page(goto, ASSETS):
    st.markdown("<h2 style='color:#e6eef8'>Select Vehicle Type</h2>", unsafe_allow_html=True)
    # asset icons expected: assets/icons/car.png, ev.png, bike.png, auto.png
    ico_path = os.path.join(ASSETS, "icons")
    car = Image.open(os.path.join(ico_path, "car.png"))
    ev = Image.open(os.path.join(ico_path, "ev.png"))
    bike = Image.open(os.path.join(ico_path, "bike.png"))
    auto = Image.open(os.path.join(ico_path, "auto.png"))

    cols = st.columns(4, gap="large")

    with cols[0]:
        st.image(car, width="stretch")
        if st.button("Car", key="sel_car"):
            st.session_state.vehicle_type = "Car"
            st.session_state.vehicle_price = 50
            goto("booking")
    with cols[1]:
        st.image(ev, width="stretch")
        if st.button("EV", key="sel_ev"):
            st.session_state.vehicle_type = "EV"
            st.session_state.vehicle_price = 100
            goto("booking")
    with cols[2]:
        st.image(bike, width="stretch")
        if st.button("Bike", key="sel_bike"):
            st.session_state.vehicle_type = "Bike"
            st.session_state.vehicle_price = 20
            goto("booking")
    with cols[3]:
        st.image(auto, width="stretch")
        if st.button("Auto", key="sel_auto"):
            st.session_state.vehicle_type = "Auto"
            st.session_state.vehicle_price = 40
            goto("booking")
    st.write("")
    if st.button("Back to Home"):
        goto("home")
