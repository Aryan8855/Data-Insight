import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime

def show_insights(df):
    """Show data insights"""
    st.subheader("💡 Key Insights")
    
    # Domain detection
    domain = detect_domain(df)
    st.info(f"🏢 **Detected Domain:** {domain}")
    
    # Statistical summary
    st.markdown("### 📊 Statistical Summary")
    
    numeric_cols = df.select_dtypes(include=[np.number]).columns
    categorical_cols = df.select_dtypes(include=['object']).columns
    
    if len(numeric_cols) > 0:
        st.markdown("#### Numeric Columns")
        st.dataframe(df[numeric_cols].describe(), use_container_width=True)
    
    if len(categorical_cols) > 0:
        st.markdown("#### Categorical Columns")
        cat_summary = pd.DataFrame({
            'Column': categorical_cols,
            'Unique Values': [df[col].nunique() for col in categorical_cols],
            'Most Common': [df[col].mode()[0] if len(df[col].mode()) > 0 else 'N/A' for col in categorical_cols],
            'Frequency': [df[col].value_counts().iloc[0] if len(df[col].value_counts()) > 0 else 0 for col in categorical_cols]
        })
        st.dataframe(cat_summary, use_container_width=True)
    
    # Key metrics
    st.markdown("### 🎯 Key Metrics")
    
    col1, col2, col3 = st.columns(3)
    
    if len(numeric_cols) > 0:
        # Highest correlation
        with col1:
            if len(numeric_cols) >= 2:
                corr_matrix = df[numeric_cols].corr()
                # Find highest correlation (excluding self)
                corr_values = corr_matrix.unstack()
                corr_values = corr_values[corr_values < 1]
                if len(corr_values) > 0:
                    max_corr = corr_values.max()
                    max_pair = corr_values.idxmax()
                    st.metric(
                        "📈 Highest Correlation",
                        f"{max_corr:.2f}",
                        f"{max_pair[0]} ↔ {max_pair[1]}"
                    )
        
        # Highest value
        with col2:
            max_col = df[numeric_cols].max().idxmax()
            max_val = df[numeric_cols].max().max()
            st.metric(
                "📊 Max Value",
                f"{max_val:,.0f}",
                f"In '{max_col}'"
            )
        
        # Average
        with col3:
            avg_col = df[numeric_cols].mean().idxmax()
            avg_val = df[numeric_cols].mean().max()
            st.metric(
                "📊 Highest Average",
                f"{avg_val:,.1f}",
                f"In '{avg_col}'"
            )
    
    # Outlier detection
    st.markdown("### 🔍 Outlier Detection")
    outliers_found = False
    
    for col in numeric_cols:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        outliers = df[(df[col] < Q1 - 1.5*IQR) | (df[col] > Q3 + 1.5*IQR)]
        
        if len(outliers) > 0:
            st.warning(f"⚠️ '{col}' has {len(outliers)} outliers ({len(outliers)/len(df)*100:.1f}%)")
            outliers_found = True
    
    if not outliers_found:
        st.success("✅ No significant outliers detected!")

def detect_domain(df):
    """Detect domain based on column names"""
    columns = [col.lower() for col in df.columns]
    col_text = ' '.join(columns)
    
    # E-commerce keywords
    ecomm_keywords = ['price', 'product', 'category', 'order', 'customer', 'sales', 'quantity', 'review', 'rating']
    # Banking keywords
    banking_keywords = ['account', 'transaction', 'balance', 'deposit', 'withdraw', 'transfer', 'loan', 'credit']
    # Healthcare keywords
    health_keywords = ['patient', 'doctor', 'diagnosis', 'symptom', 'treatment', 'medication', 'bmi', 'blood']
    
    ecomm_score = sum(1 for kw in ecomm_keywords if kw in col_text)
    banking_score = sum(1 for kw in banking_keywords if kw in col_text)
    health_score = sum(1 for kw in health_keywords if kw in col_text)
    
    scores = {
        'E-commerce': ecomm_score,
        'Banking': banking_score,
        'Healthcare': health_score
    }
    
    if max(scores.values()) == 0:
        return "📊 General (Unknown)"
    else:
        return f"🏢 {max(scores, key=scores.get)}"

def show_export(df):
    """Export cleaned data"""
    st.subheader("📥 Export Cleaned Data")
    
    st.markdown("### Download your cleaned dataset")
    
    # Convert to CSV
    csv = df.to_csv(index=False).encode('utf-8')
    
    st.download_button(
        label="💾 Download CSV",
        data=csv,
        file_name="cleaned_data.csv",
        mime="text/csv",
        use_container_width=True
    )
    
    st.markdown("---")
    st.markdown("### 📊 Dataset Statistics")
    
    st.json({
        "Rows": df.shape[0],
        "Columns": df.shape[1],
        "Missing Values": df.isnull().sum().sum(),
        "Memory Usage": f"{df.memory_usage(deep=True).sum() / 1024**2:.2f} MB"
    })