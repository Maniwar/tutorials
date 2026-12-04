import streamlit as st

NEW_URL = "https://maniwar.github.io/emv-decision-tree/"

st.set_page_config(page_title="EMV Decision Tree has moved", layout="centered")

st.title("EMV Decision Tree has moved")
st.write(
    "The decision tree tool now has its own home. It has a plain-language editor, "
    "a live expected monetary value (EMV) answer, an interactive PMI-style diagram, "
    "and exports to PowerPoint, PDF and Excel."
)
st.link_button("Open the new EMV Decision Tree", NEW_URL, type="primary")
st.caption(NEW_URL)
