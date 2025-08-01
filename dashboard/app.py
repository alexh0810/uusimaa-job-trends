#!/usr/bin/env python3
"""
Uusimaa Job Market Analytics Dashboard
Streamlit application for interactive job market analysis
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import sqlite3
from pathlib import Path
import numpy as np
from datetime import datetime

# Page configuration
st.set_page_config(
    page_title="Uusimaa Job Market Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .sidebar .sidebar-content {
        background-color: #f8f9fa;
    }
</style>
""", unsafe_allow_html=True)

@st.cache_data
def load_data():
    """Load data from SQLite database"""
    try:
        db_path = Path("../db/jobs.db")
        conn = sqlite3.connect(db_path)
        df = pd.read_sql_query("SELECT * FROM jobs_uusimaa ORDER BY year, industry", conn)
        conn.close()
        return df
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return None

def calculate_metrics(df):
    """Calculate key metrics for the dashboard"""
    if df is None or df.empty:
        return {}
    
    metrics = {}
    
    # Basic stats
    metrics['total_records'] = len(df)
    metrics['years_covered'] = f"{df['year'].min()} - {df['year'].max()}"
    metrics['industries_count'] = df['industry'].nunique()
    
    # Market totals
    yearly_totals = df.groupby('year')['jobs'].sum()
    metrics['total_jobs_2016'] = yearly_totals.iloc[0]
    metrics['total_jobs_2023'] = yearly_totals.iloc[-1]
    metrics['overall_growth'] = ((metrics['total_jobs_2023'] / metrics['total_jobs_2016']) - 1) * 100
    
    # Industry analysis
    industry_totals = df.groupby('industry')['jobs'].sum().sort_values(ascending=False)
    metrics['largest_industry'] = industry_totals.index[0]
    metrics['largest_industry_jobs'] = industry_totals.iloc[0]
    
    # Growth analysis
    industry_growth = df.groupby('industry').agg({
        'jobs': ['first', 'last']
    }).round(0)
    industry_growth.columns = ['jobs_2016', 'jobs_2023']
    industry_growth['growth_pct'] = ((industry_growth['jobs_2023'] / industry_growth['jobs_2016']) - 1) * 100
    fastest_growing = industry_growth.sort_values('growth_pct', ascending=False).iloc[0]
    metrics['fastest_growing'] = fastest_growing.name
    metrics['fastest_growth_pct'] = fastest_growing['growth_pct']
    
    return metrics

def main():
    """Main dashboard function"""
    
    # Header
    st.markdown('<h1 class="main-header">📊 Uusimaa Job Market Analytics</h1>', unsafe_allow_html=True)
    st.markdown("### Interactive Dashboard for Job Market Trends (2016-2023)")
    
    # Load data
    df = load_data()
    
    if df is None:
        st.error("Failed to load data. Please ensure the database exists and contains data.")
        return
    
    # Calculate metrics
    metrics = calculate_metrics(df)
    
    # Sidebar filters
    st.sidebar.header("📋 Filters & Controls")
    
    # Year range filter
    year_range = st.sidebar.slider(
        "Select Year Range",
        min_value=int(df['year'].min()),
        max_value=int(df['year'].max()),
        value=(int(df['year'].min()), int(df['year'].max())),
        step=1
    )
    
    # Industry filter
    all_industries = sorted(df['industry'].unique())
    selected_industries = st.sidebar.multiselect(
        "Select Industries",
        options=all_industries,
        default=all_industries[:5]  # Default to top 5
    )
    
    # Filter data based on selections
    filtered_df = df[
        (df['year'].between(year_range[0], year_range[1])) &
        (df['industry'].isin(selected_industries))
    ]
    
    # Key Metrics Row
    st.header("📈 Key Market Metrics")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric(
            label="Total Jobs (2023)",
            value=f"{metrics['total_jobs_2023']:,.0f}",
            delta=f"{metrics['overall_growth']:.1f}%"
        )
    
    with col2:
        st.metric(
            label="Industries Tracked",
            value=metrics['industries_count']
        )
    
    with col3:
        st.metric(
            label="Largest Industry",
            value=metrics['largest_industry'],
            delta=f"{metrics['largest_industry_jobs']:,.0f} jobs"
        )
    
    with col4:
        st.metric(
            label="Fastest Growing",
            value=metrics['fastest_growing'],
            delta=f"{metrics['fastest_growth_pct']:.1f}%"
        )
    
    # Main content tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📊 Market Overview", 
        "🏭 Industry Analysis", 
        "📈 Growth Trends", 
        "🔥 Heatmap", 
        "📋 Data Explorer"
    ])
    
    with tab1:
        st.header("Market Overview")
        
        # Yearly totals chart
        yearly_totals = filtered_df.groupby('year')['jobs'].sum().reset_index()
        
        fig = px.line(
            yearly_totals, 
            x='year', 
            y='jobs',
            title="Total Jobs Over Time",
            labels={'year': 'Year', 'jobs': 'Total Jobs'},
            markers=True
        )
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
        
        # Growth rate analysis
        yearly_totals['growth_pct'] = yearly_totals['jobs'].pct_change() * 100
        
        fig2 = px.bar(
            yearly_totals[yearly_totals['growth_pct'].notna()],
            x='year',
            y='growth_pct',
            title="Year-over-Year Growth Rate",
            labels={'year': 'Year', 'growth_pct': 'Growth Rate (%)'},
            color='growth_pct',
            color_continuous_scale='RdYlGn'
        )
        fig2.update_layout(height=400)
        st.plotly_chart(fig2, use_container_width=True)
    
    with tab2:
        st.header("Industry Analysis")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Industry comparison
            industry_totals = filtered_df.groupby('industry')['jobs'].sum().sort_values(ascending=False)
            
            # Create DataFrame for the bar chart
            industry_df = pd.DataFrame({
                'Industry': industry_totals.index,
                'Total Jobs': industry_totals.values
            })
            
            fig = px.bar(
                industry_df,
                x='Total Jobs',
                y='Industry',
                orientation='h',
                title="Total Jobs by Industry",
                labels={'x': 'Total Jobs', 'y': 'Industry'}
            )
            fig.update_layout(height=500)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Industry trends
            fig = px.line(
                filtered_df,
                x='year',
                y='jobs',
                color='industry',
                title="Industry Trends Over Time",
                labels={'year': 'Year', 'jobs': 'Jobs', 'industry': 'Industry'}
            )
            fig.update_layout(height=500)
            st.plotly_chart(fig, use_container_width=True)
    
    with tab3:
        st.header("Growth Trends")
        
        # Calculate growth rates
        industry_growth = filtered_df.groupby('industry').agg({
            'jobs': ['first', 'last']
        }).round(0)
        industry_growth.columns = ['jobs_start', 'jobs_end']
        industry_growth['growth_pct'] = ((industry_growth['jobs_end'] / industry_growth['jobs_start']) - 1) * 100
        industry_growth = industry_growth.sort_values('growth_pct', ascending=False)
        
        col1, col2 = st.columns(2)
        
        with col1:
            # Growth rates
            growth_df = pd.DataFrame({
                'Industry': industry_growth.index,
                'Growth Rate (%)': industry_growth['growth_pct']
            })
            
            fig = px.bar(
                growth_df,
                x='Industry',
                y='Growth Rate (%)',
                title="Industry Growth Rates",
                labels={'x': 'Industry', 'y': 'Growth Rate (%)'},
                color='Growth Rate (%)',
                color_continuous_scale='RdYlGn'
            )
            fig.update_layout(height=500, xaxis_tickangle=-45)
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Growth vs Size scatter
            scatter_df = pd.DataFrame({
                'Current Jobs': industry_growth['jobs_end'],
                'Growth Rate (%)': industry_growth['growth_pct'],
                'Industry': industry_growth.index
            })
            
            fig = px.scatter(
                scatter_df,
                x='Current Jobs',
                y='Growth Rate (%)',
                text='Industry',
                title="Growth Rate vs Current Size",
                labels={'x': 'Current Jobs', 'y': 'Growth Rate (%)'}
            )
            fig.update_traces(textposition="top center")
            fig.update_layout(height=500)
            st.plotly_chart(fig, use_container_width=True)
    
    with tab4:
        st.header("Jobs Heatmap")
        
        # Create pivot table for heatmap
        pivot_df = filtered_df.pivot(index='industry', columns='year', values='jobs')
        
        fig = px.imshow(
            pivot_df,
            title="Jobs by Industry and Year",
            labels=dict(x="Year", y="Industry", color="Jobs"),
            aspect="auto",
            color_continuous_scale="Blues"
        )
        fig.update_layout(height=600)
        st.plotly_chart(fig, use_container_width=True)
        
        # Show heatmap data
        st.subheader("Heatmap Data")
        st.dataframe(pivot_df.round(0), use_container_width=True)
    
    with tab5:
        st.header("Data Explorer")
        
        # Raw data table
        st.subheader("Filtered Data")
        st.dataframe(filtered_df, use_container_width=True)
        
        # Download button
        csv = filtered_df.to_csv(index=False)
        st.download_button(
            label="Download CSV",
            data=csv,
            file_name=f"uusimaa_jobs_{year_range[0]}_{year_range[1]}.csv",
            mime="text/csv"
        )
        
        # Summary statistics
        st.subheader("Summary Statistics")
        st.dataframe(filtered_df.describe(), use_container_width=True)
    
    # Footer
    st.markdown("---")
    st.markdown(
        """
        <div style='text-align: center; color: #666;'>
            <p>Uusimaa Job Market Analytics Dashboard | Data: 2016-2023</p>
            <p>Built with Streamlit and Plotly</p>
        </div>
        """,
        unsafe_allow_html=True
    )

if __name__ == "__main__":
    main() 