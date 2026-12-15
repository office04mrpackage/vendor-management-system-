import streamlit as st

st.set_page_config(
    page_title="Vendor Management System",
    layout="wide"
)

st.title("Vendor Management System")
st.caption("Logistics Cost Calculator")

menu = st.sidebar.radio(
    "Menu",
    [
        "Dashboard",
        "Step 1 - Vendor Registration",
        "Step 2 - Vendor Pricelist",
        "Cost Calculator"
    ]
)

if menu == "Dashboard":
    st.header("Dashboard")

elif menu == "Step 1 - Vendor Registration":
    st.header("Vendor Registration")

elif menu == "Step 2 - Vendor Pricelist":
    st.header("Vendor Pricelist & Performance")

elif menu == "Cost Calculator":
    st.header("Logistics Cost Calculator")
