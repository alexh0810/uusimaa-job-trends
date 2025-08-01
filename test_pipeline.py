#!/usr/bin/env python3
"""
Test script for Uusimaa Job Market Analytics Pipeline
Verifies all components work correctly
"""

import sys
import os
from pathlib import Path
import sqlite3
import pandas as pd
import numpy as np

def test_data_loading():
    """Test data loading from Excel"""
    print("Testing data loading...")
    try:
        from scripts.process_jobs_data import UusimaaJobProcessor
        processor = UusimaaJobProcessor(data_path="data/jobs_uusimaa_2016_2023.xlsx")
        df = processor.load_data()
        print(f"✓ Data loaded successfully: {len(df)} records")
        return True
    except Exception as e:
        print(f"✗ Data loading failed: {e}")
        return False

def test_data_cleaning():
    """Test data cleaning process"""
    print("Testing data cleaning...")
    try:
        from scripts.process_jobs_data import UusimaaJobProcessor
        processor = UusimaaJobProcessor(data_path="data/jobs_uusimaa_2016_2023.xlsx")
        processor.load_data()
        df = processor.clean_data()
        print(f"✓ Data cleaning successful: {len(df)} records after cleaning")
        return True
    except Exception as e:
        print(f"✗ Data cleaning failed: {e}")
        return False

def test_database_creation():
    """Test database creation and data insertion"""
    print("Testing database operations...")
    try:
        from scripts.process_jobs_data import UusimaaJobProcessor
        processor = UusimaaJobProcessor(data_path="data/jobs_uusimaa_2016_2023.xlsx")
        processor.load_data()
        processor.clean_data()
        processor.create_database()
        processor.insert_data()
        
        # Verify data in database
        conn = sqlite3.connect(processor.db_path)
        df = pd.read_sql_query("SELECT * FROM jobs_uusimaa", conn)
        conn.close()
        
        print(f"✓ Database operations successful: {len(df)} records in database")
        return True
    except Exception as e:
        print(f"✗ Database operations failed: {e}")
        return False

def test_analytics():
    """Test analytics calculations"""
    print("Testing analytics...")
    try:
        from scripts.process_jobs_data import UusimaaJobProcessor
        processor = UusimaaJobProcessor(data_path="data/jobs_uusimaa_2016_2023.xlsx")
        analytics = processor.run_pipeline()
        
        # Check if analytics contain expected keys
        expected_keys = ['yearly_totals', 'top_industries_by_year', 'growth_analysis']
        for key in expected_keys:
            if key not in analytics:
                print(f"✗ Missing analytics key: {key}")
                return False
        
        print("✓ Analytics calculations successful")
        return True
    except Exception as e:
        print(f"✗ Analytics failed: {e}")
        return False

def test_dashboard_imports():
    """Test dashboard imports"""
    print("Testing dashboard imports...")
    try:
        import streamlit as st
        import plotly.express as px
        import plotly.graph_objects as go
        print("✓ Dashboard imports successful")
        return True
    except Exception as e:
        print(f"✗ Dashboard imports failed: {e}")
        return False

def test_notebook_imports():
    """Test notebook imports"""
    print("Testing notebook imports...")
    try:
        import matplotlib.pyplot as plt
        import seaborn as sns
        import plotly.express as px
        import jupyter
        print("✓ Notebook imports successful")
        return True
    except Exception as e:
        print(f"✗ Notebook imports failed: {e}")
        return False

def test_data_quality():
    """Test data quality checks"""
    print("Testing data quality...")
    try:
        conn = sqlite3.connect('db/jobs.db')
        df = pd.read_sql_query("SELECT * FROM jobs_uusimaa", conn)
        conn.close()
        
        # Check for missing values
        missing_values = df.isnull().sum().sum()
        if missing_values > 0:
            print(f"✗ Found {missing_values} missing values")
            return False
        
        # Check year range
        if df['year'].min() < 2016 or df['year'].max() > 2023:
            print(f"✗ Invalid year range: {df['year'].min()} - {df['year'].max()}")
            return False
        
        # Check for negative job counts
        if (df['jobs'] < 0).any():
            print("✗ Found negative job counts")
            return False
        
        print("✓ Data quality checks passed")
        return True
    except Exception as e:
        print(f"✗ Data quality check failed: {e}")
        return False

def test_visualization_data():
    """Test that data is suitable for visualizations"""
    print("Testing visualization data...")
    try:
        conn = sqlite3.connect('db/jobs.db')
        df = pd.read_sql_query("SELECT * FROM jobs_uusimaa", conn)
        conn.close()
        
        # Test yearly totals
        yearly_totals = df.groupby('year')['jobs'].sum()
        if len(yearly_totals) < 2:
            print("✗ Insufficient data for yearly trends")
            return False
        
        # Test industry data
        industry_totals = df.groupby('industry')['jobs'].sum()
        if len(industry_totals) < 2:
            print("✗ Insufficient data for industry analysis")
            return False
        
        print("✓ Visualization data checks passed")
        return True
    except Exception as e:
        print(f"✗ Visualization data check failed: {e}")
        return False

def main():
    """Run all tests"""
    print("=" * 50)
    print("Uusimaa Job Market Analytics Pipeline - Test Suite")
    print("=" * 50)
    
    tests = [
        ("Data Loading", test_data_loading),
        ("Data Cleaning", test_data_cleaning),
        ("Database Operations", test_database_creation),
        ("Analytics", test_analytics),
        ("Dashboard Imports", test_dashboard_imports),
        ("Notebook Imports", test_notebook_imports),
        ("Data Quality", test_data_quality),
        ("Visualization Data", test_visualization_data)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n--- {test_name} ---")
        if test_func():
            passed += 1
        else:
            print(f"✗ {test_name} failed")
    
    print("\n" + "=" * 50)
    print(f"Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! Pipeline is ready to use.")
        print("\nNext steps:")
        print("1. Run 'cd scripts && python process_jobs_data.py' to process data")
        print("2. Run 'cd dashboard && streamlit run app.py' to launch dashboard")
        print("3. Open 'notebooks/eda.ipynb' for detailed analysis")
    else:
        print("❌ Some tests failed. Please check the errors above.")
        sys.exit(1)

if __name__ == "__main__":
    main() 