import streamlit as st
import os

# Set page configuration first
st.set_page_config(
    page_title="AI Smart Civic Services Platform",
    page_icon="🏙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom premium styling injection (CSS)
st.markdown("""
    <style>
    /* Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700;800&family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', 'Outfit', sans-serif;
    }
    
    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background-color: #0F172A;
        color: white;
    }
    [data-testid="stSidebar"] * {
        color: #E2E8F0 !important;
    }
    [data-testid="stSidebar"] .stRadio > div {
        gap: 8px;
    }
    
    /* Header card */
    .header-card {
        background: linear-gradient(135deg, #1E3A8A 0%, #3B82F6 100%);
        color: white;
        padding: 2.5rem;
        border-radius: 16px;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
        margin-bottom: 2rem;
    }
    
    /* Buttons */
    div.stButton > button {
        border-radius: 8px;
        font-weight: 600;
        transition: all 0.2s ease-in-out;
    }
    div.stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(59, 130, 246, 0.3);
    }
    
    /* Input fields */
    .stTextArea textarea, .stTextInput input, .stSelectbox select {
        border-radius: 8px !important;
        border: 1px solid #CBD5E1 !important;
    }
    .stTextArea textarea:focus, .stTextInput input:focus {
        border-color: #3B82F6 !important;
        box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.2) !important;
    }
    
    /* Expander card */
    .streamlit-expanderHeader {
        background-color: #F8FAFC !important;
        border-radius: 8px !important;
        border: 1px solid #E2E8F0 !important;
        font-weight: 600 !important;
        margin-bottom: 5px !important;
    }
    </style>
""", unsafe_allow_html=True)

# Imports from src
from src.database_manager import DatabaseManager
from src.ai_analyzer import AIAnalyzer
from src.complaint_manager import ComplaintManager

# Page imports
from src.pages.home import show_home
from src.pages.submit_complaint import show_submit_complaint
from src.pages.my_complaints import show_my_complaints
from src.pages.admin import show_admin_dashboard
from src.pages.management import show_complaint_management
from src.pages.analytics import show_analytics
from src.pages.ai_testing import show_ai_testing
from src.pages.about import show_about

# Initialize Singletons in Streamlit Session State
if "db_manager" not in st.session_state:
    st.session_state.db_manager = DatabaseManager()

if "ai_analyzer" not in st.session_state:
    st.session_state.ai_analyzer = AIAnalyzer()

if "complaint_manager" not in st.session_state:
    st.session_state.complaint_manager = ComplaintManager(
        st.session_state.db_manager,
        st.session_state.ai_analyzer
    )

if "page" not in st.session_state:
    st.session_state.page = "Home"

# Sidebar Navigation
st.sidebar.markdown("""
    <div style='text-align: center; padding: 1rem 0;'>
        <h2 style='color: white; margin: 0; font-size: 1.5rem; font-weight: 800;'>🏙️ CivicSmart AI</h2>
        <p style='color: #94A3B8; font-size: 0.8rem; margin: 5px 0 0 0;'>Intelligent City Portal</p>
    </div>
    <hr style='border-color: #334155; margin: 0 0 1rem 0;'>
""", unsafe_allow_html=True)

# Navigation Options
menu_options = {
    "Home": "🏠 Home",
    "Submit Complaint": "📢 Submit Complaint",
    "My Complaints": "🔍 My Complaints",
    "Admin Dashboard": "📊 Admin Dashboard",
    "Complaint Management": "⚙️ Complaint Management",
    "Analytics": "📈 Analytics",
    "AI Testing": "🧪 AI Testing",
    "About": "🤖 About"
}

# Determine selected page index from current session state
current_options = list(menu_options.keys())
default_index = current_options.index(st.session_state.page) if st.session_state.page in current_options else 0

selected_label = st.sidebar.radio(
    "Navigation", 
    options=list(menu_options.values()), 
    index=default_index,
    label_visibility="collapsed"
)

# Map label back to page name
selected_page = [k for k, v in menu_options.items() if v == selected_label][0]
st.session_state.page = selected_page

# Status Indicators in Sidebar
st.sidebar.markdown("<br><hr style='border-color: #334155; margin: 10px 0;'>", unsafe_allow_html=True)
st.sidebar.markdown("##### 🟢 System Status")

# DB status
db_count = st.session_state.db_manager.count_complaints()
st.sidebar.markdown(f"💾 **Database:** Connected ({db_count} records)")

# AI models status
ai_trained = st.session_state.ai_analyzer.is_trained()
if ai_trained:
    st.sidebar.markdown("🧠 **AI Models:** Active (TF-IDF + LR)")
else:
    st.sidebar.markdown("⚠️ **AI Models:** Fallback Mode (Untrained)")

# Page routing
if st.session_state.page == "Home":
    show_home(st.session_state.db_manager, st.session_state.complaint_manager)
elif st.session_state.page == "Submit Complaint":
    show_submit_complaint(st.session_state.db_manager, st.session_state.complaint_manager)
elif st.session_state.page == "My Complaints":
    show_my_complaints(st.session_state.db_manager, st.session_state.complaint_manager)
elif st.session_state.page == "Admin Dashboard":
    show_admin_dashboard(st.session_state.db_manager, st.session_state.complaint_manager)
elif st.session_state.page == "Complaint Management":
    show_complaint_management(st.session_state.db_manager, st.session_state.complaint_manager)
elif st.session_state.page == "Analytics":
    show_analytics(st.session_state.db_manager, st.session_state.complaint_manager)
elif st.session_state.page == "AI Testing":
    show_ai_testing(st.session_state.db_manager, st.session_state.complaint_manager, st.session_state.ai_analyzer)
elif st.session_state.page == "About":
    show_about()
