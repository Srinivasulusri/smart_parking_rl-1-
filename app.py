# app.py
import streamlit as st
import os

# ----- Page config & hide Streamlit auto-pages area -----
st.set_page_config(page_title="Smart Parking RL", page_icon="🚗", layout="wide", initial_sidebar_state="collapsed")
st.markdown("<style>section[data-testid='stSidebarNav']{display:none!important;}</style>", unsafe_allow_html=True)

# ----- session defaults -----
if "page" not in st.session_state:
    st.session_state.page = "home"
if "vehicle_type" not in st.session_state:
    st.session_state.vehicle_type = None
if "vehicle_price" not in st.session_state:
    st.session_state.vehicle_price = 0
if "booking" not in st.session_state:
    st.session_state.booking = {}
if "env" not in st.session_state:
    st.session_state.env = None
if "Q_table" not in st.session_state:
    st.session_state.Q_table = None
if "path_taken" not in st.session_state:
    st.session_state.path_taken = []

ASSETS = os.path.join(os.getcwd(), "assets")  # must exist

def goto(page):
    st.session_state.page = page
    # avoid st.rerun inside callbacks — direct navigation via button checks in pages

# load pages from folder app_pages
from app_pages import _load
PAGES = _load.load_pages()

# sidebar: simple admin + reset
with st.sidebar:
    st.markdown("## Admin")
    if st.button("Admin Dashboard"):
        goto("admin")
    if st.button("Reset All"):
        keys = list(st.session_state.keys())
        for k in keys:
            del st.session_state[k]
        st.session_state.page = "home"
        st.experimental_rerun()

# render current page
page = st.session_state.page
if page in PAGES:
    PAGES[page](goto, ASSETS)
else:
    st.error("Page not found: " + str(page))
