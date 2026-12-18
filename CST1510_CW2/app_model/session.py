import streamlit as st

def init_session():
    if "logged_in" not in st.session_state:
        st.session_state["logged_in"] = False
    if "user" not in st.session_state:
        st.session_state["user"] = None
    if "username" not in st.session_state:
        st.session_state["username"] = None
    if "role" not in st.session_state:
        st.session_state["role"] = None

def is_logged_in():
    init_session()
    return st.session_state.get("logged_in", False)

def get_current_user():
    init_session()
    return st.session_state.get("user")

def require_login():
    init_session()
    if not st.session_state.get("logged_in"):
        st.warning("Please log in to continue.")
        st.stop()
    return st.session_state.get("user")

def login_user(user):
    init_session()
    st.session_state["logged_in"] = True
    st.session_state["user"] = user
    st.session_state["username"] = user.get("username") if isinstance(user, dict) else None
    st.session_state["role"] = user.get("role") if isinstance(user, dict) else None
    return user

def logout_user():
    init_session()
    for key in ["logged_in", "user", "username", "role"]:
        st.session_state[key] = False if key == "logged_in" else None


def log_in(username, role=None):
    init_session()
    st.session_state["logged_in"] = True
    st.session_state["user"] = username
    st.session_state["username"] = username
    st.session_state["role"] = role
    return username

def log_out():
    return logout_user()