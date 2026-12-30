
import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Road Accident Analysis Dashboard")

df = pd.read_csv("cleaned_road_accidents.csv")

# KPI Cards
c1, c2 = st.columns(2)

c1.metric("Total Accidents", len(df))
c2.metric("Total Casualties",
          int(df["Number_of_Casualties"].sum()))

# Accident Location Chart
fig1 = px.bar(
    df["Local_Authority_(District)"].value_counts().head(10),
    title="Accidents by Location"
)
st.plotly_chart(fig1)

# Accident Severity Chart
fig2 = px.pie(
    df,
    names="Accident_Severity",
    title="Accident Severity"
)
st.plotly_chart(fig2)

# Weather Chart
fig3 = px.bar(
    df["Weather_Conditions"].value_counts(),
    title="Accidents by Weather"
)
st.plotly_chart(fig3)

st.success("Dashboard Generated Successfully!")
