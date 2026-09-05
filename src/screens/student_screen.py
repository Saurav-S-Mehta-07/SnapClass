import streamlit as st

from src.components.header import header_dashboard
from src.components.footer import footer_dashboard
from src.ui.base_layout import style_background_dashboard, style_base_layout

def student_screen():
    style_background_dashboard()
    style_base_layout()

    col1, col2 = st.columns(2)
    
    with col1:
      header_dashboard()   
    with col2:
       if st.button("go back to home", type="secondary", shortcut="control+backspace", key="loginbackhome"):
          st.session_state["login_type"] = None  
          st.rerun()

    st.header("Login using FaceID", text_alignment="center")
    st.camera_input("Position your face in the center")
    footer_dashboard()