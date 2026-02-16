import streamlit as st
from add_update import get_add_update_tab
from analytics_ui import get_analytics_by_month, get_analytics_by_category
st.title("Expense Management System")


tab1, tab2, tab3 = st.tabs(["Add/Update", "Analytics by category", "Analytics by month"])

with tab1:
    get_add_update_tab()

with tab2:
    get_analytics_by_category()

with tab3:
    get_analytics_by_month()


