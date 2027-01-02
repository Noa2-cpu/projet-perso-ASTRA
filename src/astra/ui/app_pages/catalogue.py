import streamlit as st
import pandas as pd
from astra.database.database import Database
from astra.services.planet_service import PlanetService

database = Database("data/astra.db")
database.create_tables()

service = PlanetService(database)

planets = service.get_all()

df = pd.DataFrame(planets)

st.title("Catalogue des planètes")

with st.container(border=True):
    st.header("Catalogue astronomique")

    research = st.text_input("Rechercher", placeholder="nom d'une planète")

    search = service.search_by_name(research)
    df_search = pd.DataFrame(search)

    if research:
        if df_search.empty:
            st.info("Aucune planète n'a été trouvée.")
        else:
            st.dataframe(df_search, width='stretch', hide_index=True)
    else:
        if df.empty:
            st.info("Le catalogue est vide.")
        else:
            st.dataframe(df, width='stretch', hide_index=True)