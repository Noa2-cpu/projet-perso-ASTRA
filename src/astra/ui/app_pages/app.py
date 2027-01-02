import streamlit as st
import pandas as pd
from astra.database.database import Database
from astra.services.planet_service import PlanetService
from astra.models.planet import Planet

st.title("ASTRA -- Space Exploration")
st.subheader("Bienvenue dans votre centre de contrôle spatial.")

st.write("Projet personnel visant à apprendre python et l'ia.")


database = Database("data/astra.db")
database.create_tables()

service = PlanetService(database)

planets = service.get_all()

df = pd.DataFrame(planets)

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
            

with st.form("form_add"):
    st.header("Ajouter une planète :")
    name = st.text_input("Entrer le nom de la planète :")
    mass = st.number_input("Entrer sa masse :", min_value=0.01)
    radius = st.number_input("Entrer son rayon :", min_value=0.01)
    o_period = st.number_input("Entrer sa période orbitale :", min_value=0.01)
    submitted = st.form_submit_button("Enregistrer la planète.")
    
    if submitted:
        try:
            nouv = Planet(name = name,
                          mass= mass,
                          radius= radius,
                          orbital_period= o_period)
            
            service.add_planet(nouv)
            st.success("Planète ajoutée avec succès.")
            st.rerun()
        except ValueError as e:
            st.error(str(e))


names = [planet.name for planet in planets]

if names:
    st.header("Modifier une planète :")
    name = st.selectbox("Planète à modifier :", names)

    with st.form("form_update"):
        planet = service.get_by_name(name)

        mass = st.number_input("Modifier sa masse :", min_value=0.01, value=planet.mass, key=f"mass_{name}")
        radius = st.number_input("Modifier son rayon :", min_value=0.01, value=planet.radius, key=f"radius_{name}")
        o_period = st.number_input("Modifier sa période orbitale :", min_value=0.01, value=planet.orbital_period, key=f"orbital_period_{name}")
        submitted = st.form_submit_button("Enregistrer les modifications.")

        if submitted:
            try:
                service.update_planet(name, mass, radius, o_period)
                st.success("Planète modifiée avec succès.")
                st.rerun()
            except ValueError as e:
                st.error(str(e))

    with st.form("form_supp"):
        st.header("Supprimer une planète :")
        name2 = st.selectbox("Planète à supprimer :", names)
        submitted2 = st.form_submit_button("Supprimer la planète.")
        
        if submitted2:
            try:
                service.remove_planet(name2)
                st.success("Planète supprimée avec succès.")
                st.rerun()
            except ValueError as e:
                st.error(str(e))
else:
    st.info("Il n'existe aucune planète.")

