import streamlit as st

st.sidebar.title("ASTRA")

page = st.navigation(
    [
        st.Page("app_pages/dashboard.py", title="Accueil"),
        st.Page("app_pages/catalogue.py", title="Catalogue"),
        st.Page("app_pages/management.py", title="Gestion"),
        st.Page("app_pages/about.py", title="A propos"),
    ]
)
page.run()

