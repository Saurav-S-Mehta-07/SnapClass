import streamlit as st

def footer_home():
    logo_url = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTEYlaBWt_S_-f7htGPIIG3oNpeO_5En7XgT9QFPxk2zw&s=10"
    st.markdown(f"""
  
       <div style="display:flex; justify-content:center; align-items:center; gap:6px; color:white">
            <p style="color:white; font-weight:500;">Created with &hearts; by </p>
            <p sytle="color:white"><b><i>@Saurav S. Mehta</i></b></p>
       </div>

    """, unsafe_allow_html=True)


def footer_dashboard():
    logo_url = "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTEYlaBWt_S_-f7htGPIIG3oNpeO_5En7XgT9QFPxk2zw&s=10"
    st.markdown(f"""
  
       <div style="display:flex; justify-content:center; align-items:center; gap:6px; color:white">
            <p style="color:black; font-weight:500;">Created with &hearts; by <b><i>@Saurav S. Mehta</i></b></p>
       </div>

    """, unsafe_allow_html=True)