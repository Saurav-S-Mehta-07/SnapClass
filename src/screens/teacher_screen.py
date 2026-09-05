import streamlit as st

from src.components.header import header_dashboard
from src.components.footer import footer_dashboard
from src.ui.base_layout import style_background_dashboard, style_base_layout
from src.database.db import check_teacher_exists, create_teacher, teacher_login

def teacher_screen():
    style_background_dashboard()
    style_base_layout()

    if "teacher_data" in st.session_state:
       teacher_dashboard()
    elif 'teacher_login_type' not in st.session_state or st.session_state.teacher_login_type=="login":
        teacher_screen_login()
    elif st.session_state.teacher_login_type == "register":
        teacher_screen_register()



def teacher_dashboard():
   teacher_data = st.session_state.teacher_data

   st.header(f"""welcome {teacher_data["name"]}!""")


def login_teacher(teacher_username, teacher_pass):
   if not teacher_username or not teacher_pass:
      return False

   teacher = teacher_login(teacher_username, teacher_pass)

   if teacher :
      st.session_state.user_role = 'teacher'
      st.session_state.teacher_data = teacher
      st.session_state.is_logged_in = True
      return True

   return False

def teacher_screen_login():
   col1, col2 = st.columns(2)

   with col1:
     header_dashboard()   
   with col2:
      if st.button("go back to home", type="secondary", shortcut="control+backspace", key="loginbackhome"):
         st.session_state["login_type"] = None  
         st.rerun() 

   st.space()
   st.header("Login using password", text_alignment="center")
   st.space()
   teacher_username = st.text_input("Username : ", placeholder="enter username")
   teacher_pass = st.text_input("Password : ", placeholder="enter password", type="password")

   st.divider()

   btcol1, btcol2 = st.columns(2)
   with btcol1:
      if st.button("Login", icon=":material/passkey:", shortcut="control+enter", width="stretch", key="teacherlogin"):
         if login_teacher(teacher_username, teacher_pass):
            st.toast("welcome back!", icon="👋")
            import time
            time.sleep(2)
            st.rerun()
         else:
            st.error("Invalid username and password combo")
   with btcol2:
      if st.button("Register Instead",type="primary", icon=":material/passkey:", width="stretch", key="teacherregisterintead"):
         st.session_state.teacher_login_type = "register"
         st.rerun()

   footer_dashboard()


def register_teacher(teacher_username,teacher_name, teacher_pass, teacher_pass_confirm):
   if(not teacher_username or not teacher_name or not teacher_pass_confirm or not teacher_pass):
      return False, "All Fields are required"

   if check_teacher_exists(teacher_username):
      return False, "Username already taken"

   if teacher_pass != teacher_pass_confirm:
      return False, "Password doesn't match"

   try:
      create_teacher(teacher_username, teacher_pass, teacher_name)
      return True, "Successfully Created: Login Now"
   except Exception as e:
      return False, "Unexpected Error!"
   

def teacher_screen_register():

    col1, col2 = st.columns(2)
    
    with col1:
      header_dashboard()   
    with col2:
       if st.button("go back to home", type="secondary", shortcut="control+backspace", key="registerbackhome"):
          st.session_state["login_type"] = None 
          st.rerun()  

    st.space()
    st.header("Register your teacher profile", text_alignment="center")
    st.space()

    teacher_username = st.text_input("Username : ", placeholder="enter username")
    teacher_name = st.text_input("Enter Name : ", placeholder="enter name")

    teacher_pass = st.text_input("Password : ", placeholder="enter password", type="password")
    teacher_pass_confirm = st.text_input("Confirm Password : ", placeholder="confirm your password", type="password")


    st.divider()

    btcol1, btcol2 = st.columns(2)
    with btcol1:
       if st.button("Register now", icon=":material/passkey:", width="stretch",key="teacherregister"):
          success, message = register_teacher(teacher_username,teacher_name, teacher_pass, teacher_pass_confirm)
          if success:
             st.success(message)
             import time
             time.sleep(2)
             st.session_state.teacher_login_type = "login"
             st.rerun()
          else:
             st.error(message)
    with btcol2:
       if st.button("Login Instead",type="primary", icon=":material/passkey:", shortcut="control+enter", width="stretch", key="teacherlogininstead"):
          st.session_state.teacher_login_type = "login"
          st.rerun()


    footer_dashboard()