import streamlit as st


def style_background_home():
    st.markdown("""
        <style>

        .stApp {
            background-color: #5865F2 !important;
            opacity: 1 !important;
            filter: none !important;
        }

        .stApp div[data-testid="stColumn"] {
            background-color: #E0E3FF !important;
            opacity: 1 !important;
            filter: none !important;
            padding: 2.5rem !important;
            border-radius: 5rem !important;
        }

        </style>
    """, unsafe_allow_html=True)


def style_background_dashboard():
    st.markdown("""
        <style>

        .stApp {
            background-color: #E0E3FF !important;
            opacity: 1 !important;
            filter: none !important;
        }

        </style>
    """, unsafe_allow_html=True)


def style_base_layout():
    st.markdown("""
        <style>

        @import url('https://fonts.googleapis.com/css2?family=Climate+Crisis&family=Outfit:wght@100..900&display=swap');

        /* Hide Streamlit UI */
        #MainMenu,
        footer,
        header {
            visibility: hidden;
        }

        /* Main container */
        .block-container {
            padding-top: 1.5rem !important;
        }

        /* Headings */
        h1 {
            font-family: 'Climate Crisis', sans-serif !important;
            font-size: 3.5rem !important;
            line-height: 1.1 !important;
            margin-bottom: 0 !important;
        }

        h2 {
            font-family: 'Climate Crisis', sans-serif !important;
            font-size: 2rem !important;
            line-height: 0.9 !important;
            margin-bottom: 0 !important;
        }

        h3,
        h4,
        p {
            font-family: 'Outfit', sans-serif !important;
        }

        /* Primary button */
        button {
            border-radius: 1.5rem !important;
            background-color: #5865F2 !important;
            color: #FFFFFF !important;
            padding: 10px 20px !important;
            border: none !important;
            opacity: 1 !important;
            filter: none !important;
            transition: transform 0.25s ease-in-out !important;
        }

        /* Secondary button */
        button[kind="secondary"] {
            border-radius: 1.5rem !important;
            background-color: #EB459E !important;
            color: #FFFFFF !important;
            padding: 10px 20px !important;
            border: none !important;
            opacity: 1 !important;
            filter: none !important;
        }

        /* Tertiary button */
        button[kind="tertiary"] {
            border-radius: 1.5rem !important;
            background-color: #000000 !important;
            color: #FFFFFF !important;
            padding: 10px 20px !important;
            border: none !important;
            opacity: 1 !important;
            filter: none !important;
        }

        /* Button hover */
        button:hover {
            transform: scale(1.05);
        }

        </style>
    """, unsafe_allow_html=True)