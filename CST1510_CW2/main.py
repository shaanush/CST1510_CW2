"""
main.py - Week 11: the home page. Register and log in here.

Run it:  streamlit run main.py
"""

import streamlit as st

from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.session import init_session, log_in, log_out
from app_model.users import get_user, login_user, register_user
st.set_page_config(page_title="CST1510 DATA APP", layout="wide")
import requests
import pandas as pd

st.markdown("""
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@600;700&display=swap" rel="stylesheet">


<style>

    /* Tabs - Login / Register bubble box */
    div[data-testid="stTabs"] button {


    button:hover {
        background-color: #EF4444 !important;
        color: white !important;
        border-color: #EF4444 !important;
    }
    /* 1. First line font - attractive */
    h1 {
        font-family: 'Poppins', sans-serif !important;
        font-weight: 700 !important;
        letter-spacing: -1px;
        color: #FFFFFF !important;
    }
</style>
 
""", unsafe_allow_html=True)
# Simple styling for login page - hover effects

######################
st.markdown("""                                                     
<style>
       
        background-color: #1e1e1e !important;
        border: 1px solid #333 !important;
        border-radius: 20px !important;
        padding: 8px 20px !important;
        margin-right: 8px !important;
    }
    div[data-testid="stTabs"] button:hover {
        background-color: green !important;
        border: 1px solid green !important;
        color: white !important;
        border-radius: 20px !important;
        transform: scale(1.1) !important;
    }

        /* Username and Password boxes - whole box grows, text stays */
    div[data-testid="stTextInput"] {
        transition: 0.2s;
    }
    div[data-testid="stTextInput"]:has(input:focus) {
        transform: scale(1.02);
        transform-origin: left center;
        width: 97% !important;
    }

    
    /* Press Enter text - make it look like a small green label */
    div[data-testid="stForm"] small {
        background-color: green;
        color: white;
        padding: 3px 8px;
        border-radius: 10px;
    }

    /* Log in button - green on hover */
    div[data-testid="stFormSubmitButton"] button:hover {
        background-color: green;
        color: white;
        border-color: green;
    }
    div[data-testid="stTextInput"] button:hover {
    background: transparent !important;
}
div[data-testid="stTextInput"] button:hover svg {
    color: red !important;
    fill: red !important;
    stroke: red !important;

}
</style>
""", unsafe_allow_html=True)

init_session()

conn = connect_database()
create_user_table(conn)

#st.title("CST1510 Data App - by Sahil")
st.markdown("""
<div style="background-color:#1E3A8A; padding:18px; border-radius:12px; color:white; font-size:32px; font-weight:800; text-align:center;">
CST1510 Data App - BY SAHIL 🕵️
</div>
""", unsafe_allow_html=True)
print()
if not st.session_state["logged_in"]:
    st.markdown("""
    <div style="background-color:#1E88E5; padding:15px; border-radius:10px; color:white; font-size:20px; font-weight:600; text-align:center;">
    🔐 Log in to access your data dashboard.
    </div>
    """, unsafe_allow_html=True)

if st.session_state["logged_in"]:

    st.sidebar.title("🌍 CST 1510 DATA APP ")
    st.sidebar.markdown("Monitoring Platform 📋")
    st.sidebar.divider()
    page = st.sidebar.radio("Navigate", ["🏠 Dashboard", "🌍 Earthquakes", "🔐 Login & Security", "📊 Insights"])
    if page == "🏠 Dashboard":
        

        st.write("Use the menu on the left: **Data**, **Dashboard** and **Manage**.")
        st.subheader("Dashboard")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("""
            <div style="background-color:#16A34A; padding:20px; border-radius:15px; color:white;">
                <div style="font-size:14px; opacity:0.9;">Status</div>
                <div style="font-size:28px; font-weight:700;">✅ Logged in</div>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown("""
            <div style="background-color:#2563EB; padding:20px; border-radius:15px; color:white;">
                <div style="font-size:14px; opacity:0.9;">User</div>
                <div style="font-size:28px; font-weight:700;">👤 shaan</div>
            </div>
            """, unsafe_allow_html=True)

        st.write("")

        if st.button("Log out"):
                log_out()
                st.rerun()

                #st.header("Welcome to My Streamlit 🕵️ ")
                st.markdown('<div style="display:inline-block; background-color:#16A34A;color:white; padding:8px 16px; border-radius:20px; font-weight:600;">✅ You are logged in as shaan.</div>', unsafe_allow_html=True)
                st.markdown(f"""
        <div style="background-color:#1E3A8A; padding:12px 32px; border-radius:8px; color:white; font-size:26px; font-weight:700; font-family:'Segoe UI', Arial, sans-serif; text-align:center; width:fit-content; margin:0 auto;">
        Welcome, {st.session_state["username"]} 👋
        </div>
        """, unsafe_allow_html=True)

        
    elif page == "🌍 Earthquakes":
        st.title("Week 8 - 🌍 Earthquakes")

    # --- LOCK FOR WEEK 8 ---
    
            
        url = "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_day.geojson"
        data = requests.get(url).json()
        rows = []
        for f in data["features"]:
                props = f["properties"]
                coords = f["geometry"]["coordinates"]
                rows.append({"Place": props["place"], "Magnitude": props["mag"], "lon": coords[0], "lat": coords[1]})
        df = pd.DataFrame(rows)
        st.metric("Total Earthquakes Today", len(df))
        st.metric("Biggest Magnitude", df["Magnitude"].max())
        with st.container(border=True):
            st.subheader("Earthquake Map")
        st.markdown("""<style>div[data-testid="stVerticalBlockBorderWrapper"]{background-color:#FF8C00 !important;border:3px solid #FF8C00 !important;border-radius:20px !important;}</style>""", unsafe_allow_html=True)
        with st.container(border=True):
            import pydeck as pdk
            layer = pdk.Layer(
                "ScatterplotLayer",
                data=df,
                get_position=["lon", "lat"],
                get_radius="Magnitude * 20000",
                get_color=[255, 0, 0],
                pickable=True,
                opacity=0.7,
            )
            view = pdk.ViewState(latitude=20, longitude=0, zoom=1.2)
            st.pydeck_chart(pdk.Deck(layers=[layer], initial_view_state=view))
        st.subheader("Earthquake Data")
        st.dataframe(df)

    elif page == "🔐 Login & Security":
            st.title("🔐 Login & Security")
            st.write("Week 9 - Hashing and Auth")
            st.info("This page will show password hashing with SHA256.")
    
    elif page == "📊 Insights":
            st.title("📊 Insights")
            st.write("Week 10 - Final Insights")
            st.info("This page will show final charts and summary.")
        
else:
    st.title("Login / Register")
    login_tab, register_tab = st.tabs(["Login", "Register"])

    with login_tab:
        with st.form("login_form"):
            username = st.text_input("Username", placeholder="Enter your username")
            password = st.text_input("Password", type="password", placeholder="Enter your password")
            submitted = st.form_submit_button("Login")

        if submitted:
            login_ok, message = login_user(conn, username, password)
            if login_ok:
                log_in(username, "user")  # username and role from database
                st.rerun()
            else:
                st.markdown(f"""
                <div style="background-color:#D50000; padding:9px; border-radius:7px; color:white; font-size:15px; font-weight:700;">
                {message}
                </div>
                """, unsafe_allow_html=True)

    with register_tab:
        with st.form("register_form"):
            new_name = st.text_input("Choose a name", placeholder="Enter a username, then press Tab for password")
            new_password = st.text_input("Choose a password (8+ characters)", type="password", placeholder="Press TAB to confirm")
            confirm = st.text_input("Confirm password", type="password", placeholder="Re-enter Password")
            registered = st.form_submit_button("Register")

        if registered:
            if new_password != confirm:
                st.error("The two passwords do not match.")
            else:
                ok, message = register_user(conn, new_name, new_password)
                if ok:
                    st.success(message)
                else:
                    st.error(message)

conn.close()


    
