import streamlit as st
import pandas as pd
import numpy as np

def show_cleaning_options(df):
    """Show data cleaning options"""
    st.subheader("🧹 Data Cleaning")
    
    # Show missing values
    st.markdown("### 📊 Missing Values")
    missing_df = pd.DataFrame({
        'Column': df.columns,
        'Missing Count': df.isnull().sum().values,
        'Missing %': (df.isnull().sum() / len(df) * 100).round(2).values
    })
    missing_df = missing_df[missing_df['Missing Count'] > 0]
    
    if len(missing_df) > 0:
        st.dataframe(missing_df, use_container_width=True)
        
        # Cleaning options
        st.markdown("### 🧹 Cleaning Options")
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("🔄 Fill Missing Values"):
                with st.spinner("Filling missing values..."):
                    for col in df.columns:
                        if df[col].dtype in ['float64', 'int64']:
                            df[col].fillna(df[col].mean(), inplace=True)
                        else:
                            df[col].fillna(df[col].mode()[0], inplace=True)
                    st.success("✅ Missing values filled successfully!")
                    st.rerun()
        
        with col2:
            if st.button("🗑️ Drop Missing Values"):
                with st.spinner("Dropping rows with missing values..."):
                    df.dropna(inplace=True)
                    st.success(f"✅ Dropped rows with missing values. New shape: {df.shape}")
                    st.rerun()
    else:
        st.info("✅ No missing values found!")
    
    # Duplicates
    st.markdown("---")
    st.markdown("### 🔄 Duplicates")
    duplicates = df.duplicated().sum()
    
    if duplicates > 0:
        st.warning(f"⚠️ Found {duplicates} duplicate rows")
        if st.button("🗑️ Remove Duplicates"):
            df.drop_duplicates(inplace=True)
            st.success(f"✅ Removed duplicates. New shape: {df.shape}")
            st.rerun()
    else:
        st.info("✅ No duplicates found!")
    
    # Data types conversion
    st.markdown("---")
    st.markdown("### 🔄 Convert Data Types")
    
    for col in df.columns:
        if df[col].dtype == 'object':
            # Try to convert to numeric
            try:
                df[col] = pd.to_numeric(df[col])
                st.success(f"✅ Converted '{col}' to numeric")
            except:
                pass
            
            # Try to convert to datetime
            try:
                df[col] = pd.to_datetime(df[col])
                st.success(f"✅ Converted '{col}' to datetime")
            except:
                pass
    
    return df