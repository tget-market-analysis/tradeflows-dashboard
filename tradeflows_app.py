import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Trade Flows Dashboard",
    layout="wide"
)

# st.title("Trade Flows Dashboard")
st.markdown("<h3 style='margin-bottom:5px'>Trade Flows Dashboard</h3>", unsafe_allow_html=True)

powerbi_url = (
    "https://app.powerbi.com/reportEmbed"
    "?reportId=1700cdaf-b04c-48fb-80e1-1597f8451cd5"
    "&autoAuth=true"
    "&ctid=45efe66a-3822-4ba9-b35b-216704c8976a"
    "&filterPaneEnabled=false"
    "&navContentPaneEnabled=true"
)

components.iframe(
    powerbi_url,
    height=900,
    scrolling=True
)