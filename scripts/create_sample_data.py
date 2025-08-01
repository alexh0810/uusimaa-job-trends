#!/usr/bin/env python3
"""
Create sample Uusimaa job market data for testing the analytics pipeline
"""

import pandas as pd
import numpy as np
from pathlib import Path

def create_sample_data():
    """Create realistic sample data for Uusimaa job market (2016-2023)"""
    
    # Define industries based on Finnish economy
    industries = [
        'Information Technology',
        'Healthcare',
        'Manufacturing',
        'Financial Services',
        'Education',
        'Construction',
        'Retail',
        'Transportation',
        'Public Administration',
        'Professional Services',
        'Energy',
        'Media & Communications'
    ]
    
    # Create base data for each industry-year combination
    data = []
    years = range(2016, 2024)
    
    # Base job counts for each industry (realistic for Uusimaa region)
    base_jobs = {
        'Information Technology': 45000,
        'Healthcare': 85000,
        'Manufacturing': 65000,
        'Financial Services': 35000,
        'Education': 40000,
        'Construction': 55000,
        'Retail': 70000,
        'Transportation': 45000,
        'Public Administration': 60000,
        'Professional Services': 30000,
        'Energy': 15000,
        'Media & Communications': 25000
    }
    
    # Growth trends for each industry (annual growth rates)
    growth_trends = {
        'Information Technology': 0.08,  # Strong growth
        'Healthcare': 0.03,              # Steady growth
        'Manufacturing': 0.01,           # Slow growth
        'Financial Services': 0.02,      # Moderate growth
        'Education': 0.015,              # Slow growth
        'Construction': 0.025,           # Moderate growth
        'Retail': 0.005,                 # Very slow growth
        'Transportation': 0.02,          # Moderate growth
        'Public Administration': 0.01,   # Slow growth
        'Professional Services': 0.04,   # Good growth
        'Energy': 0.015,                 # Slow growth
        'Media & Communications': 0.03   # Steady growth
    }
    
    # Create data with realistic trends and some randomness
    for year in years:
        for industry in industries:
            base = base_jobs[industry]
            growth_rate = growth_trends[industry]
            
            # Calculate jobs for this year with some variation
            years_since_2016 = year - 2016
            trend_factor = (1 + growth_rate) ** years_since_2016
            
            # Add some random variation (±5%)
            random_factor = np.random.normal(1.0, 0.05)
            
            jobs = int(base * trend_factor * random_factor)
            
            # Ensure minimum reasonable job count
            jobs = max(jobs, 1000)
            
            data.append({
                'Year': year,
                'Industry': industry,
                'Jobs_in_Uusimaa': jobs
            })
    
    # Create DataFrame
    df = pd.DataFrame(data)
    
    # Add some missing values and inconsistencies for testing data cleaning
    # Remove a few random records to simulate missing data
    missing_indices = np.random.choice(len(df), size=5, replace=False)
    df.loc[missing_indices, 'Jobs_in_Uusimaa'] = np.nan
    
    # Add some inconsistent industry names
    inconsistent_indices = np.random.choice(len(df), size=3, replace=False)
    df.loc[inconsistent_indices, 'Industry'] = ['  IT  ', 'healthcare ', 'Manufacturing']
    
    # Add some invalid years
    invalid_year_indices = np.random.choice(len(df), size=2, replace=False)
    df.loc[invalid_year_indices, 'Year'] = [2015, 2025]
    
    return df

def main():
    """Create and save sample data"""
    print("Creating sample Uusimaa job market data...")
    
    # Create data
    df = create_sample_data()
    
    # Ensure data directory exists
    data_dir = Path("../data")
    data_dir.mkdir(parents=True, exist_ok=True)
    
    # Save to Excel
    output_path = data_dir / "jobs_uusimaa_2016_2023.xlsx"
    df.to_excel(output_path, index=False)
    
    print(f"Sample data created and saved to {output_path}")
    print(f"Total records: {len(df)}")
    print(f"Years: {df['Year'].min()} - {df['Year'].max()}")
    print(f"Industries: {df['Industry'].nunique()}")
    print(f"Missing values: {df.isnull().sum().sum()}")
    
    # Show sample of the data
    print("\nSample data (first 10 rows):")
    print(df.head(10).to_string(index=False))

if __name__ == "__main__":
    main() 