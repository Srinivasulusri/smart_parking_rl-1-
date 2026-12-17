# app_pages/_load.py
import importlib

def load_pages():
    pages = {}
    pages['login'] = importlib.import_module('app_pages.0_login').page
    pages['home'] = importlib.import_module('app_pages.1_home').page
    pages['vehicle'] = importlib.import_module('app_pages.2_vehicle').page
    pages['booking'] = importlib.import_module('app_pages.3_booking').page
    pages['simulation'] = importlib.import_module('app_pages.4_simulation').page
    pages['summary'] = importlib.import_module('app_pages.5_summary').page
    pages['admin'] = importlib.import_module('app_pages.admin_dashboard').page
    return pages
