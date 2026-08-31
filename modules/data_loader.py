import streamlit as st
import pandas as pd
import numpy as np

def load_data(uploaded_file):
    """Load CSV or Excel file with duplicate column name handling"""
    try:
        if uploaded_file.name.endswith('.csv'):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)
        
        # Handle duplicate column names
        if df.columns.duplicated().any():
            st.markdown("""
            <div style="background: rgba(255, 165, 0, 0.1); border: 1px solid rgba(255, 165, 0, 0.2); border-radius: 12px; padding: 0.8rem 1.2rem; margin: 0.5rem 0;">
                <p style="color: #ffa502; margin: 0;">⚠️ Duplicate column names detected! Renaming them...</p>
            </div>
            """, unsafe_allow_html=True)
            
            cols = pd.Series(df.columns)
            for dup in cols[cols.duplicated()].unique():
                dup_indices = cols[cols == dup].index
                for i, idx in enumerate(dup_indices):
                    if i > 0:
                        cols[idx] = f"{dup}_{i}"
            
            df.columns = cols
            st.markdown(f"""
            <div style="background: rgba(46, 213, 115, 0.05); border: 1px solid rgba(46, 213, 115, 0.1); border-radius: 12px; padding: 0.8rem 1.2rem; margin: 0.5rem 0;">
                <p style="color: #2ed573; margin: 0;">✅ Renamed duplicate columns: {', '.join(cols[cols.str.contains('_\\d+$')].tolist())}</p>
            </div>
            """, unsafe_allow_html=True)
        
        return df
    except Exception as e:
        st.error(f"❌ Error loading file: {str(e)}")
        return None

def show_overview(df):
    """Display dataset overview with dark theme"""
    st.subheader("📋 Dataset Overview")
    
    # Metric cards
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="metric-card">
            <span class="metric-icon">📊</span>
            <div class="metric-value">{df.shape[0]:,}</div>
            <div class="metric-label">Total Rows</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="metric-card">
            <span class="metric-icon">📋</span>
            <div class="metric-value">{df.shape[1]}</div>
            <div class="metric-label">Total Columns</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <span class="metric-icon">💾</span>
            <div class="metric-value">{df.memory_usage(deep=True).sum() / 1024**2:.2f} MB</div>
            <div class="metric-label">Memory Usage</div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        missing = df.isnull().sum().sum()
        badge_class = "badge-success" if missing == 0 else "badge-warning" if missing < 100 else "badge-danger"
        badge_text = "✅ Clean" if missing == 0 else f"⚠️ {missing} issues"
        
        st.markdown(f"""
        <div class="metric-card">
            <span class="metric-icon">⚠️</span>
            <div class="metric-value">{missing}</div>
            <div class="metric-label">Missing Values</div>
            <span class="badge {badge_class}" style="margin-top: 0.5rem; display: inline-block;">{badge_text}</span>
        </div>
        """, unsafe_allow_html=True)
    
    # Data preview
    st.subheader("🔍 Data Preview")
    st.dataframe(df.head(10), use_container_width=True)
    
    # Column information
    st.subheader("📋 Column Information")
    col_info = pd.DataFrame({
        'Column': df.columns,
        'Type': df.dtypes.astype(str),
        'Non-Null': df.count().values,
        'Null %': (df.isnull().sum() / len(df) * 100).round(2).values,
        'Unique': df.nunique().values
    })
    st.dataframe(col_info, use_container_width=True, height=300)
    
    # Data types summary
    st.subheader("📊 Data Types Summary")
    dtype_counts = df.dtypes.value_counts()
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.bar_chart(dtype_counts)
    
    with col2:
        st.markdown("""
        <div style="background: rgba(255, 255, 255, 0.03); padding: 1.2rem; border-radius: 12px; border: 1px solid rgba(255, 255, 255, 0.05);">
            <h4 style="color: rgba(255, 255, 255, 0.8); margin: 0 0 0.8rem 0;">Quick Stats</h4>
        """, unsafe_allow_html=True)
        
        for dtype, count in dtype_counts.items():
            st.markdown(f"""
            <div style="display: flex; justify-content: space-between; padding: 0.4rem 0; border-bottom: 1px solid rgba(255, 255, 255, 0.03);">
                <span style="color: rgba(255, 255, 255, 0.6);">{dtype}</span>
                <span style="color: rgba(255, 255, 255, 0.9); font-weight: 600;">{count}</span>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    return df