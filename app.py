import streamlit as st
import pandas as pd
from modules import data_loader, data_cleaner, data_analyzer, visualizer
import time

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="DataInsight Pro - Auto EDA Tool",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- CUSTOM CSS (Dark Theme Professional) ----------
st.markdown("""
<style>
    /* Global Dark Theme */
    .stApp {
        background: #0a0e1a;
        background-image: 
            radial-gradient(ellipse at 10% 20%, rgba(102, 126, 234, 0.05) 0%, transparent 50%),
            radial-gradient(ellipse at 90% 80%, rgba(118, 75, 162, 0.05) 0%, transparent 50%),
            linear-gradient(135deg, #0a0e1a 0%, #141b2d 100%);
        min-height: 100vh;
    }
    
    /* Main Container */
    .main-container {
        background: rgba(20, 27, 45, 0.7);
        backdrop-filter: blur(20px);
        border-radius: 20px;
        padding: 2rem;
        border: 1px solid rgba(255, 255, 255, 0.05);
        box-shadow: 0 20px 60px rgba(0, 0, 0, 0.5);
    }
    
    /* Main Header - Glassmorphism */
    .main-header {
        background: linear-gradient(135deg, rgba(102, 126, 234, 0.2) 0%, rgba(118, 75, 162, 0.2) 100%);
        backdrop-filter: blur(20px);
        padding: 2.5rem;
        border-radius: 20px;
        border: 1px solid rgba(255, 255, 255, 0.08);
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 10px 40px rgba(0, 0, 0, 0.3);
        animation: slideDown 0.8s ease-out;
        position: relative;
        overflow: hidden;
    }
    
    .main-header::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle at 30% 50%, rgba(102, 126, 234, 0.1) 0%, transparent 50%),
                    radial-gradient(circle at 70% 50%, rgba(118, 75, 162, 0.1) 0%, transparent 50%);
        animation: shimmer 10s ease-in-out infinite;
    }
    
    @keyframes shimmer {
        0%, 100% { transform: translate(0, 0); }
        50% { transform: translate(10%, 5%); }
    }
    
    .main-header h1 {
        font-size: 3.8rem;
        font-weight: 800;
        margin: 0;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 50%, #f093fb 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-shadow: none;
        position: relative;
        z-index: 1;
        letter-spacing: -1px;
    }
    
    .main-header .subtitle {
        font-size: 1.2rem;
        color: rgba(255, 255, 255, 0.7);
        margin: 0.5rem 0 0 0;
        position: relative;
        z-index: 1;
        letter-spacing: 0.5px;
    }
    
    .main-header .subtitle span {
        color: #667eea;
        font-weight: 600;
    }
    
    /* Animations */
    @keyframes slideDown {
        from {
            transform: translateY(-50px);
            opacity: 0;
        }
        to {
            transform: translateY(0);
            opacity: 1;
        }
    }
    
    @keyframes fadeInUp {
        from {
            transform: translateY(30px);
            opacity: 0;
        }
        to {
            transform: translateY(0);
            opacity: 1;
        }
    }
    
    @keyframes pulse {
        0%, 100% { transform: scale(1); opacity: 1; }
        50% { transform: scale(1.05); opacity: 0.8; }
    }
    
    @keyframes glow {
        0%, 100% { box-shadow: 0 0 20px rgba(102, 126, 234, 0.2); }
        50% { box-shadow: 0 0 40px rgba(102, 126, 234, 0.4); }
    }
    
    /* Metric Cards - Dark Glassmorphism */
    .metric-card {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(10px);
        padding: 1.8rem 1.5rem;
        border-radius: 16px;
        border: 1px solid rgba(255, 255, 255, 0.06);
        text-align: center;
        transition: all 0.4s cubic-bezier(0.165, 0.84, 0.44, 1);
        animation: fadeInUp 0.6s ease-out;
        position: relative;
        overflow: hidden;
    }
    
    .metric-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: linear-gradient(135deg, rgba(102, 126, 234, 0.05) 0%, rgba(118, 75, 162, 0.05) 100%);
        opacity: 0;
        transition: opacity 0.4s ease;
    }
    
    .metric-card:hover {
        transform: translateY(-8px);
        border-color: rgba(102, 126, 234, 0.3);
        box-shadow: 0 10px 40px rgba(0, 0, 0, 0.3);
        animation: glow 2s ease-in-out;
    }
    
    .metric-card:hover::before {
        opacity: 1;
    }
    
    .metric-card .metric-icon {
        font-size: 2rem;
        display: block;
        margin-bottom: 0.5rem;
        position: relative;
        z-index: 1;
    }
    
    .metric-card .metric-value {
        font-size: 2.8rem;
        font-weight: 700;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        position: relative;
        z-index: 1;
        letter-spacing: -1px;
    }
    
    .metric-card .metric-label {
        color: rgba(255, 255, 255, 0.6);
        font-size: 0.95rem;
        margin-top: 0.5rem;
        position: relative;
        z-index: 1;
        font-weight: 400;
    }
    
    /* Feature Cards - Dark Theme */
    .feature-card {
        background: rgba(255, 255, 255, 0.03);
        backdrop-filter: blur(10px);
        padding: 2.5rem 2rem;
        border-radius: 16px;
        border: 1px solid rgba(255, 255, 255, 0.06);
        text-align: center;
        transition: all 0.4s cubic-bezier(0.165, 0.84, 0.44, 1);
        height: 100%;
        position: relative;
        overflow: hidden;
    }
    
    .feature-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: linear-gradient(135deg, rgba(102, 126, 234, 0.05) 0%, rgba(118, 75, 162, 0.05) 100%);
        opacity: 0;
        transition: opacity 0.4s ease;
    }
    
    .feature-card:hover {
        transform: translateY(-10px);
        border-color: rgba(102, 126, 234, 0.3);
        box-shadow: 0 10px 40px rgba(0, 0, 0, 0.3);
    }
    
    .feature-card:hover::before {
        opacity: 1;
    }
    
    .feature-card .icon {
        font-size: 3.5rem;
        margin-bottom: 1.2rem;
        display: block;
        position: relative;
        z-index: 1;
    }
    
    .feature-card h3 {
        color: rgba(255, 255, 255, 0.9);
        font-weight: 600;
        position: relative;
        z-index: 1;
        font-size: 1.2rem;
    }
    
    .feature-card p {
        color: rgba(255, 255, 255, 0.5);
        font-size: 0.9rem;
        position: relative;
        z-index: 1;
        line-height: 1.6;
    }
    
    /* Sidebar Dark Theme */
    .css-1d391kg {
        background: linear-gradient(180deg, rgba(10, 14, 26, 0.95) 0%, rgba(20, 27, 45, 0.95) 100%);
        backdrop-filter: blur(20px);
        border-right: 1px solid rgba(255, 255, 255, 0.05);
    }
    
    .css-1d391kg .stMarkdown {
        color: rgba(255, 255, 255, 0.8);
    }
    
    .sidebar-content {
        background: rgba(255, 255, 255, 0.03);
        padding: 1.2rem;
        border-radius: 12px;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.06);
        margin: 0.8rem 0;
    }
    
    .sidebar-content h4 {
        color: rgba(255, 255, 255, 0.9);
        margin: 0 0 0.3rem 0;
    }
    
    .sidebar-content p {
        color: rgba(255, 255, 255, 0.5);
        font-size: 0.85rem;
        margin: 0;
    }
    
    /* Buttons Dark Theme */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.7rem 2.5rem;
        border-radius: 30px;
        font-weight: 600;
        transition: all 0.3s ease;
        width: 100%;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        font-size: 0.85rem;
    }
    
    .stButton > button:hover {
        transform: scale(1.05);
        box-shadow: 0 5px 30px rgba(102, 126, 234, 0.4);
    }
    
    .stButton > button:active {
        transform: scale(0.95);
    }
    
    /* Tabs Dark Theme */
    .stTabs [data-baseweb="tab-list"] {
        gap: 1.5rem;
        background: rgba(255, 255, 255, 0.03);
        padding: 0.5rem;
        border-radius: 16px;
        border: 1px solid rgba(255, 255, 255, 0.06);
        backdrop-filter: blur(10px);
        margin-bottom: 2rem;
    }
    
    .stTabs [data-baseweb="tab"] {
        height: 3rem;
        border-radius: 12px;
        font-weight: 500;
        transition: all 0.3s ease;
        color: rgba(255, 255, 255, 0.5);
        font-size: 0.9rem;
        padding: 0 1.5rem;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background: rgba(102, 126, 234, 0.1);
        color: rgba(255, 255, 255, 0.8);
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
        color: white !important;
        box-shadow: 0 4px 20px rgba(102, 126, 234, 0.3);
    }
    
    /* Progress Bar Dark */
    .stProgress > div > div {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
    }
    
    .stProgress > div {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 10px;
        height: 6px !important;
    }
    
    /* Alert Boxes Dark */
    .stAlert {
        border-radius: 12px;
        border-left: 4px solid;
        background: rgba(255, 255, 255, 0.03) !important;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.06) !important;
        color: rgba(255, 255, 255, 0.8) !important;
    }
    
    .stAlert [data-testid="stMarkdownContainer"] {
        color: rgba(255, 255, 255, 0.8) !important;
    }
    
    /* Dataframes Dark */
    .dataframe {
        border-radius: 12px !important;
        overflow: hidden !important;
        border: 1px solid rgba(255, 255, 255, 0.06) !important;
        background: rgba(255, 255, 255, 0.02) !important;
    }
    
    .dataframe thead tr th {
        background: rgba(102, 126, 234, 0.1) !important;
        color: rgba(255, 255, 255, 0.8) !important;
        font-weight: 600 !important;
        padding: 0.8rem !important;
    }
    
    .dataframe tbody tr td {
        color: rgba(255, 255, 255, 0.7) !important;
        padding: 0.6rem 0.8rem !important;
        border-bottom: 1px solid rgba(255, 255, 255, 0.03) !important;
    }
    
    .dataframe tbody tr:hover {
        background: rgba(102, 126, 234, 0.05) !important;
    }
    
    /* Badge Dark */
    .badge {
        display: inline-block;
        padding: 0.25rem 1rem;
        border-radius: 20px;
        font-weight: 600;
        font-size: 0.75rem;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    .badge-success {
        background: rgba(46, 213, 115, 0.15);
        color: #2ed573;
        border: 1px solid rgba(46, 213, 115, 0.2);
    }
    
    .badge-warning {
        background: rgba(255, 165, 0, 0.15);
        color: #ffa502;
        border: 1px solid rgba(255, 165, 0, 0.2);
    }
    
    .badge-danger {
        background: rgba(255, 71, 87, 0.15);
        color: #ff4757;
        border: 1px solid rgba(255, 71, 87, 0.2);
    }
    
    /* Info/Warning boxes dark */
    .stInfo, .stWarning, .stSuccess, .stError {
        background: rgba(255, 255, 255, 0.03) !important;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.06) !important;
        color: rgba(255, 255, 255, 0.8) !important;
    }
    
    /* Select boxes dark */
    .stSelectbox > div > div {
        background: rgba(255, 255, 255, 0.03) !important;
        border-color: rgba(255, 255, 255, 0.06) !important;
        color: rgba(255, 255, 255, 0.8) !important;
    }
    
    .stSelectbox label {
        color: rgba(255, 255, 255, 0.6) !important;
    }
    
    /* Sliders dark */
    .stSlider > div > div > div {
        background: rgba(102, 126, 234, 0.2) !important;
    }
    
    .stSlider > div > div > div > div {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%) !important;
    }
    
    /* File uploader dark */
    .stFileUploader > div {
        background: rgba(255, 255, 255, 0.03) !important;
        border: 2px dashed rgba(255, 255, 255, 0.1) !important;
        border-radius: 12px !important;
        color: rgba(255, 255, 255, 0.5) !important;
    }
    
    .stFileUploader > div:hover {
        border-color: rgba(102, 126, 234, 0.3) !important;
        background: rgba(102, 126, 234, 0.05) !important;
    }
    
    /* Chart containers dark */
    .stPlotlyChart {
        background: rgba(255, 255, 255, 0.02) !important;
        border-radius: 12px !important;
        padding: 0.5rem !important;
        border: 1px solid rgba(255, 255, 255, 0.05) !important;
    }
    
    /* Scrollbar dark */
    ::-webkit-scrollbar {
        width: 8px;
        height: 8px;
    }
    
    ::-webkit-scrollbar-track {
        background: rgba(255, 255, 255, 0.02);
    }
    
    ::-webkit-scrollbar-thumb {
        background: rgba(102, 126, 234, 0.3);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: rgba(102, 126, 234, 0.5);
    }
    
    /* Typography */
    h1, h2, h3, h4, h5, h6 {
        color: rgba(255, 255, 255, 0.9) !important;
    }
    
    p, li, span {
        color: rgba(255, 255, 255, 0.6) !important;
    }
    
    /* Divider */
    hr {
        border-color: rgba(255, 255, 255, 0.05) !important;
        margin: 2rem 0 !important;
    }
    
    /* Metrics in columns */
    .stMetric {
        background: rgba(255, 255, 255, 0.03) !important;
        padding: 1rem !important;
        border-radius: 12px !important;
        border: 1px solid rgba(255, 255, 255, 0.05) !important;
    }
    
    .stMetric label {
        color: rgba(255, 255, 255, 0.6) !important;
    }
    
    .stMetric .stMetricValue {
        color: rgba(255, 255, 255, 0.9) !important;
    }
</style>
""", unsafe_allow_html=True)

# ---------- HEADER ----------
st.markdown("""
<div class="main-header">
    <h1>🚀 DataInsight Pro</h1>
    <p class="subtitle">Intelligent Auto-EDA Tool · <span>Upload</span> · <span>Analyze</span> · <span>Visualize</span> in Seconds</p>
</div>
""", unsafe_allow_html=True)

# ---------- SIDEBAR ----------
with st.sidebar:
    st.markdown("""
    <div style="text-align: center; padding: 1.5rem 0 1rem 0;">
        <span style="font-size: 4rem;">📊</span>
        <h2 style="color: white; margin: 0.5rem 0 0 0; font-weight: 700; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">DataInsight</h2>
        <p style="color: rgba(255,255,255,0.4); font-size: 0.8rem; letter-spacing: 2px; text-transform: uppercase;">Professional Edition</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    st.markdown("""
    <div class="sidebar-content">
        <h4>📤 Upload Data</h4>
        <p>Supported: CSV, Excel</p>
    </div>
    """, unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader(
        "Choose a file",
        type=['csv', 'xlsx'],
        help="Upload CSV or Excel file",
        label_visibility="collapsed"
    )
    
    st.markdown("""
    <div class="sidebar-content">
        <h4>📊 Sample Datasets</h4>
        <p>Try with demo data</p>
    </div>
    """, unsafe_allow_html=True)
    
    sample_dataset = st.selectbox(
        "Try with sample data",
        ["None", "E-commerce Sales", "Banking Transactions", "Healthcare Records"],
        label_visibility="collapsed"
    )
    
    st.markdown("---")
    
    st.markdown("""
    <div style="text-align: center; color: rgba(255,255,255,0.3); font-size: 0.75rem; padding: 1rem 0;">
        <p>🚀 Version 3.0</p>
        <p>Made with ❤️ by DataInsight</p>
        <div style="margin-top: 0.5rem;">
            <span style="display: inline-block; width: 6px; height: 6px; background: #2ed573; border-radius: 50%; margin-right: 5px;"></span>
            <span style="color: rgba(255,255,255,0.2);">System Online</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ---------- MAIN CONTENT ----------
if uploaded_file is not None:
    with st.spinner("🔍 Analyzing your data..."):
        time.sleep(1)
        df = data_loader.load_data(uploaded_file)
    
    if df is not None:
        st.balloons()
        
        # Success message with dark theme
        st.markdown("""
        <div style="background: rgba(46, 213, 115, 0.05); border: 1px solid rgba(46, 213, 115, 0.1); border-radius: 12px; padding: 1rem; margin-bottom: 1.5rem;">
            <p style="color: #2ed573; margin: 0; font-weight: 500;">✅ Data loaded successfully! Explore the insights below.</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Progress bar
        progress_bar = st.progress(0)
        for i in range(100):
            time.sleep(0.01)
            progress_bar.progress(i + 1)
        progress_bar.empty()
        
        # Tabs
        tab1, tab2, tab3, tab4, tab5 = st.tabs([
            "📋 Overview", 
            "🧹 Clean Data", 
            "📊 Visualizations", 
            "💡 Insights",
            "📥 Export"
        ])
        
        with tab1:
            data_loader.show_overview(df)
            
        with tab2:
            df = data_cleaner.show_cleaning_options(df)
            
        with tab3:
            try:
                visualizer.show_visualizations(df)
            except Exception as e:
                st.error(f"❌ Error in visualizations: {str(e)}")
                st.info("💡 Try cleaning your data first or check for duplicate columns")
            
        with tab4:
            data_analyzer.show_insights(df)
            
        with tab5:
            data_analyzer.show_export(df)
            
elif sample_dataset != "None":
    st.info(f"📊 Loading sample: **{sample_dataset}**")
    st.warning("⚠️ Please upload your own CSV file or use the sample data generator.")

else:
    # Welcome message with dark theme
    st.markdown("""
    <div style="text-align: center; padding: 3rem 0 2rem 0;">
        <h2 style="color: rgba(255, 255, 255, 0.9);">👋 Welcome to DataInsight Pro</h2>
        <p style="color: rgba(255, 255, 255, 0.5); font-size: 1.1rem;">Upload your dataset to unlock powerful insights</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Feature cards
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <span class="icon">📤</span>
            <h3>Upload Any Data</h3>
            <p>Support for CSV, Excel files with automatic duplicate handling</p>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown("""
        <div class="feature-card">
            <span class="icon">🤖</span>
            <h3>Auto Analysis</h3>
            <p>Smart data profiling, domain detection, and statistical insights</p>
        </div>
        """, unsafe_allow_html=True)
        
    with col3:
        st.markdown("""
        <div class="feature-card">
            <span class="icon">📊</span>
            <h3>Smart Visualizations</h3>
            <p>Auto-generated charts based on your data type and structure</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="feature-card">
            <span class="icon">🧹</span>
            <h3>Data Cleaning</h3>
            <p>Handle missing values, duplicates, and data type conversion</p>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        st.markdown("""
        <div class="feature-card">
            <span class="icon">💡</span>
            <h3>Key Insights</h3>
            <p>Detect outliers, correlations, and domain-specific patterns</p>
        </div>
        """, unsafe_allow_html=True)
        
    with col3:
        st.markdown("""
        <div class="feature-card">
            <span class="icon">📥</span>
            <h3>Export Results</h3>
            <p>Download cleaned data and share insights with your team</p>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Footer stats
    st.markdown("""
    <div style="display: flex; justify-content: center; gap: 3rem; padding: 1.5rem 0;">
        <div style="text-align: center;">
            <div style="font-size: 2rem; font-weight: 700; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">10K+</div>
            <div style="color: rgba(255,255,255,0.3); font-size: 0.8rem;">Active Users</div>
        </div>
        <div style="text-align: center;">
            <div style="font-size: 2rem; font-weight: 700; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">1M+</div>
            <div style="color: rgba(255,255,255,0.3); font-size: 0.8rem;">Rows Processed</div>
        </div>
        <div style="text-align: center;">
            <div style="font-size: 2rem; font-weight: 700; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">99.9%</div>
            <div style="color: rgba(255,255,255,0.3); font-size: 0.8rem;">Uptime</div>
        </div>
    </div>
    """, unsafe_allow_html=True)