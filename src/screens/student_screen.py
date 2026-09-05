import streamlit as st
from PIL import Image
import numpy as np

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
    photo_source = st.camera_input("Position your face in the center")
    if photo_source:
       np.array(Image.open(photo_source))
    footer_dashboard()