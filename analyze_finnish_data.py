#!/usr/bin/env python3
"""
Script to analyze and transform Finnish Statistics data format
"""

import pandas as pd
import numpy as np
from pathlib import Path

def analyze_finnish_data():
    """Analyze the Finnish Statistics data format"""
    
    print("=" * 60)
    print("Analyzing Finnish Statistics Data Format")
    print("=" * 60)
    
    try:
        # Load the data
        df = pd.read_excel('data/jobs_uusimaa_2016_2023.xlsx', header=None)
        
        print(f"\n📊 Raw Data Overview:")
        print(f"Shape: {df.shape}")
        print(f"First 20 rows:")
        print(df.head(20).to_string())
        
        # Find the header row and data structure
        print(f"\n🔍 Looking for data structure...")
        
        # Look for year headers
        for i, row in df.iterrows():
            if any(str(year) in str(cell) for year in [2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023] for cell in row):
                print(f"Row {i} contains years: {row.tolist()}")
        
        # Look for industry categories
        for i, row in df.iterrows():
            if any('Maatalous' in str(cell) or 'Teollisuus' in str(cell) or 'Rakentaminen' in str(cell) for cell in row):
                print(f"Row {i} contains industries: {row.tolist()}")
        
        # Look for region names
        for i, row in df.iterrows():
            if any('Helsinki' in str(cell) or 'Espoo' in str(cell) or 'Vantaa' in str(cell) for cell in row):
                print(f"Row {i} contains regions: {row.tolist()}")
        
        # Try to find the actual data structure
        print(f"\n📋 Attempting to identify data structure...")
        
        # Look for rows that might contain actual data
        for i in range(min(50, len(df))):
            row = df.iloc[i]
            # Check if this row has numeric data
            numeric_count = sum(1 for cell in row if pd.notna(cell) and str(cell).replace('.', '').replace(',', '').isdigit())
            if numeric_count > 3:  # If more than 3 cells contain numbers
                print(f"Row {i} might contain data: {row.tolist()}")
        
    except Exception as e:
        print(f"Error analyzing data: {e}")
        import traceback
        traceback.print_exc()

def transform_finnish_data():
    """Transform Finnish data to our expected format"""
    
    print(f"\n🔄 Attempting to transform data...")
    
    try:
        # Try different approaches to read the data
        # Approach 1: Skip rows to find the right header
        for skip_rows in range(10):
            try:
                df = pd.read_excel('data/jobs_uusimaa_2016_2023.xlsx', skiprows=skip_rows)
                if len(df.columns) > 3 and any('2016' in str(col) for col in df.columns):
                    print(f"Found potential header at skip_rows={skip_rows}")
                    print(f"Columns: {df.columns.tolist()}")
                    print(f"First few rows:")
                    print(df.head().to_string())
                    break
            except:
                continue
        
        # Approach 2: Read with specific parameters
        df = pd.read_excel('data/jobs_uusimaa_2016_2023.xlsx', header=None)
        
        # Find the year row
        year_row = None
        for i, row in df.iterrows():
            if any(str(year) in str(cell) for year in [2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023] for cell in row):
                year_row = i
                print(f"Found year row at index {i}: {row.tolist()}")
                break
        
        # Find the industry row
        industry_row = None
        for i, row in df.iterrows():
            if any('Maatalous' in str(cell) or 'Teollisuus' in str(cell) for cell in row):
                industry_row = i
                print(f"Found industry row at index {i}: {row.tolist()}")
                break
        
        if year_row is not None and industry_row is not None:
            print(f"\n📊 Data structure identified:")
            print(f"Year row: {year_row}")
            print(f"Industry row: {industry_row}")
            
            # Extract years from the year row
            years = []
            for cell in df.iloc[year_row]:
                if pd.notna(cell) and str(cell).isdigit() and 2016 <= int(cell) <= 2023:
                    years.append(int(cell))
            
            print(f"Years found: {years}")
            
            # Extract industries from the industry row
            industries = []
            for cell in df.iloc[industry_row]:
                if pd.notna(cell) and isinstance(cell, str) and len(cell) > 3:
                    industries.append(cell)
            
            print(f"Industries found: {industries[:5]}...")  # Show first 5
            
    except Exception as e:
        print(f"Error transforming data: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    analyze_finnish_data()
    transform_finnish_data() 