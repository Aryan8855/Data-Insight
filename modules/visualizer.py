import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import matplotlib.pyplot as plt
import seaborn as sns

def show_visualizations(df):
    """Auto-generate visualizations based on data"""
    st.subheader("📊 Auto-Generated Visualizations")
    
    # Ensure unique column names
    if df.columns.duplicated().any():
        st.warning("⚠️ Fixing duplicate column names...")
        cols = pd.Series(df.columns)
        for dup in cols[cols.duplicated()].unique():
            dup_indices = cols[cols == dup].index
            for i, idx in enumerate(dup_indices):
                if i > 0:
                    cols[idx] = f"{dup}_{i}"
        df.columns = cols
    
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    categorical_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()
    
    if len(numeric_cols) == 0 and len(categorical_cols) == 0:
        st.warning("No columns to visualize!")
        return
    
    # Create tabs for different chart types
    tabs = []
    tab_names = []
    
    # Distribution plots
    if len(numeric_cols) > 0:
        tab_names.append("📈 Distributions")
    
    if len(categorical_cols) > 0:
        tab_names.append("📊 Categories")
    
    if len(numeric_cols) >= 2:
        tab_names.append("🔗 Relationships")
    
    if len(numeric_cols) >= 1 and len(categorical_cols) >= 1:
        tab_names.append("📊 Group Analysis")
    
    if not tab_names:
        st.warning("No suitable columns for visualization!")
        return
    
    tabs = st.tabs(tab_names)
    tab_idx = 0
    
    # Tab 1: Distributions
    if len(numeric_cols) > 0:
        with tabs[tab_idx]:
            st.markdown("### Distribution of Numeric Columns")
            
            # Let user select which column
            selected_col = st.selectbox(
                "Select column to visualize",
                numeric_cols,
                key="dist_col"
            )
            
            col1, col2 = st.columns(2)
            
            with col1:
                try:
                    # Histogram
                    fig = px.histogram(
                        df, x=selected_col,
                        title=f"Distribution of {selected_col}",
                        color_discrete_sequence=['#FF4B4B']
                    )
                    fig.update_layout(showlegend=False)
                    st.plotly_chart(fig, use_container_width=True)
                except Exception as e:
                    st.error(f"Error creating histogram: {str(e)}")
            
            with col2:
                try:
                    # Box plot
                    fig = px.box(
                        df, y=selected_col,
                        title=f"Box Plot of {selected_col}",
                        color_discrete_sequence=['#0068C9']
                    )
                    fig.update_layout(showlegend=False)
                    st.plotly_chart(fig, use_container_width=True)
                except Exception as e:
                    st.error(f"Error creating box plot: {str(e)}")
        
        tab_idx += 1
    
    # Tab 2: Categories
    if len(categorical_cols) > 0:
        with tabs[tab_idx]:
            st.markdown("### Categorical Analysis")
            
            selected_cat = st.selectbox(
                "Select categorical column",
                categorical_cols,
                key="cat_col"
            )
            
            # Value counts
            value_counts = df[selected_cat].value_counts().head(10)
            
            if len(value_counts) > 0:
                col1, col2 = st.columns(2)
                
                with col1:
                    try:
                        # Bar chart
                        fig = px.bar(
                            x=value_counts.index,
                            y=value_counts.values,
                            title=f"Top Categories in {selected_cat}",
                            color=value_counts.index,
                            color_discrete_sequence=px.colors.qualitative.Set3
                        )
                        fig.update_layout(showlegend=False)
                        st.plotly_chart(fig, use_container_width=True)
                    except Exception as e:
                        st.error(f"Error creating bar chart: {str(e)}")
                
                with col2:
                    try:
                        # Pie chart
                        fig = px.pie(
                            values=value_counts.values,
                            names=value_counts.index,
                            title=f"Category Distribution"
                        )
                        st.plotly_chart(fig, use_container_width=True)
                    except Exception as e:
                        st.error(f"Error creating pie chart: {str(e)}")
            else:
                st.info(f"Column '{selected_cat}' has no data to display")
        
        tab_idx += 1
    
    # Tab 3: Relationships
    if len(numeric_cols) >= 2:
        with tabs[tab_idx]:
            st.markdown("### Relationships Between Columns")
            
            col1, col2 = st.columns(2)
            
            with col1:
                try:
                    x_col = st.selectbox("X-axis", numeric_cols, key="scatter_x")
                    y_col = st.selectbox("Y-axis", numeric_cols, key="scatter_y")
                    
                    if x_col and y_col:
                        # Remove rows with null values for these columns
                        plot_df = df[[x_col, y_col]].dropna()
                        
                        if len(plot_df) > 0:
                            fig = px.scatter(
                                plot_df, x=x_col, y=y_col,
                                title=f"{x_col} vs {y_col}",
                                trendline="ols"
                            )
                            st.plotly_chart(fig, use_container_width=True)
                        else:
                            st.warning(f"No valid data for {x_col} vs {y_col}")
                except Exception as e:
                    st.error(f"Error creating scatter plot: {str(e)}")
            
            with col2:
                try:
                    # Correlation heatmap
                    st.markdown("#### Correlation Matrix")
                    corr_data = df[numeric_cols].dropna()
                    
                    if len(corr_data) > 0:
                        corr = corr_data.corr()
                        
                        fig = go.Figure(data=go.Heatmap(
                            z=corr.values,
                            x=corr.columns,
                            y=corr.columns,
                            colorscale='RdBu',
                            zmin=-1,
                            zmax=1
                        ))
                        fig.update_layout(height=400)
                        st.plotly_chart(fig, use_container_width=True)
                    else:
                        st.warning("Not enough data for correlation matrix")
                except Exception as e:
                    st.error(f"Error creating correlation matrix: {str(e)}")
        
        tab_idx += 1
    
    # Tab 4: Group Analysis
    if len(numeric_cols) >= 1 and len(categorical_cols) >= 1:
        with tabs[tab_idx]:
            st.markdown("### Group Analysis")
            
            cat_col = st.selectbox("Group by", categorical_cols, key="group_cat")
            num_col = st.selectbox("Value", numeric_cols, key="group_num")
            
            try:
                # Group by
                grouped = df.groupby(cat_col)[num_col].agg(['mean', 'count']).reset_index()
                grouped = grouped.sort_values('mean', ascending=False).head(10)
                
                if len(grouped) > 0:
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        # Bar chart
                        fig = px.bar(
                            grouped, x=cat_col, y='mean',
                            title=f"Average {num_col} by {cat_col}",
                            color=cat_col,
                            color_discrete_sequence=px.colors.qualitative.Set3
                        )
                        fig.update_layout(showlegend=False)
                        st.plotly_chart(fig, use_container_width=True)
                    
                    with col2:
                        # Box plot
                        fig = px.box(
                            df, x=cat_col, y=num_col,
                            title=f"Distribution of {num_col} by {cat_col}"
                        )
                        st.plotly_chart(fig, use_container_width=True)
                else:
                    st.warning("No data available for group analysis")
            except Exception as e:
                st.error(f"Error in group analysis: {str(e)}")