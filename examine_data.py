#!/usr/bin/env python3
"""
Script to examine the actual data file structure
"""

import pandas as pd
import numpy as np
from pathlib import Path

def examine_data():
    """Examine the actual data file"""
    
    print("=" * 60)
    print("Examining Actual Data File Structure")
    print("=" * 60)
    
    try:
        # Load the data
        df = pd.read_excel('data/jobs_uusimaa_2016_2023.xlsx')
        
        print(f"\n📊 Data Overview:")
        print(f"Shape: {df.shape}")
        print(f"Columns: {list(df.columns)}")
        print(f"Data types: {df.dtypes.to_dict()}")
        
        print(f"\n📋 First 10 rows:")
        print(df.head(10).to_string(index=False))
        
        print(f"\n📈 Data Statistics:")
        print(df.describe())
        
        print(f"\n🔍 Missing Values:")
        print(df.isnull().sum())
        
        print(f"\n📅 Unique Values:")
        for col in df.columns:
            if df[col].dtype == 'object':
                print(f"{col}: {df[col].nunique()} unique values")
                print(f"  Sample values: {df[col].unique()[:5].tolist()}")
            else:
                print(f"{col}: {df[col].nunique()} unique values")
                print(f"  Range: {df[col].min()} - {df[col].max()}")
        
        print(f"\n📊 Column Analysis:")
        for col in df.columns:
            print(f"\n{col}:")
            print(f"  Type: {df[col].dtype}")
            print(f"  Non-null count: {df[col].count()}")
            if df[col].dtype == 'object':
                print(f"  Sample values: {df[col].dropna().unique()[:3].tolist()}")
            else:
                print(f"  Min: {df[col].min()}, Max: {df[col].max()}")
        
    except Exception as e:
        print(f"Error examining data: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    examine_data() 