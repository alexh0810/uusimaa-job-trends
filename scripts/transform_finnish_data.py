#!/usr/bin/env python3
"""
Finnish Statistics data transformer
"""

import pandas as pd
import numpy as np
from pathlib import Path
import re

def transform_finnish_data():
    """Transform Finnish Statistics data to our expected format"""
    
    print("=" * 60)
    print("Finnish Statistics Data Transformer")
    print("=" * 60)
    
    try:
        # Read the raw data (the original Finnish Statistics file)
        df = pd.read_excel('../data/jobs_uusimaa_2016_2023.xlsx', header=None)
        
        print(f"📊 Raw data shape: {df.shape}")
        
        # Define Uusimaa municipalities
        uusimaa_municipalities = [
            'Helsinki', 'Espoo', 'Vantaa', 'Kauniainen', 'Hyvinkää', 
            'Järvenpää', 'Kerava', 'Kirkkonummi', 'Mäntsälä', 
            'Nurmijärvi', 'Pornainen', 'Sipoo', 'Tuusula', 'Vihti'
        ]
        
        years = [2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023]
        transformed_data = []
        
        # Process each region
        for i, row in df.iterrows():
            if i < 5:  # Skip header rows
                continue
                
            first_cell = str(row.iloc[0]) if pd.notna(row.iloc[0]) else ""
            
            # Check if this is a region row
            if any(region in first_cell for region in uusimaa_municipalities):
                region_name = first_cell.strip()
                print(f"Processing region: {region_name}")
                
                # Look for industry data in subsequent rows
                for j in range(i + 1, min(i + 50, len(df))):
                    next_row = df.iloc[j]
                    second_cell = str(next_row.iloc[1]) if pd.notna(next_row.iloc[1]) else ""
                    
                    # Check if this is an industry row
                    if (second_cell.startswith('A ') or second_cell.startswith('B ') or 
                        second_cell.startswith('C ') or second_cell.startswith('D ') or
                        second_cell.startswith('E ') or second_cell.startswith('F ') or
                        second_cell.startswith('G ') or second_cell.startswith('H ') or
                        second_cell.startswith('I ') or second_cell.startswith('J ') or
                        second_cell.startswith('K ') or second_cell.startswith('L ') or
                        second_cell.startswith('M ') or second_cell.startswith('N ') or
                        second_cell.startswith('O ') or second_cell.startswith('P ') or
                        second_cell.startswith('Q ') or second_cell.startswith('R ') or
                        second_cell.startswith('S ') or second_cell.startswith('T ') or
                        second_cell.startswith('U ') or second_cell.startswith('X ')):
                        
                        # Extract industry name (remove the letter prefix)
                        industry_name = second_cell.split(' ', 1)[1] if ' ' in second_cell else second_cell
                        
                        # Clean industry name
                        industry_name = industry_name.strip()
                        
                        # Extract job numbers for each year
                        for k, year in enumerate(years):
                            job_count = next_row.iloc[k + 2]  # +2 because first two columns are region and industry
                            
                            if pd.notna(job_count) and str(job_count).replace('.', '').replace(',', '').isdigit():
                                job_count = int(float(job_count))
                                
                                transformed_data.append({
                                    'Year': year,
                                    'Industry': industry_name,
                                    'Jobs_in_Uusimaa': job_count,
                                    'Region': region_name
                                })
                        
                        print(f"  - {industry_name}: {[next_row.iloc[k + 2] for k in range(len(years))]}")
                
                # Continue processing other regions (don't break)
        
        # Create the transformed DataFrame
        transformed_df = pd.DataFrame(transformed_data)
        
        print(f"\n📈 Transformed data shape: {transformed_df.shape}")
        
        if len(transformed_df) == 0:
            print("⚠️  No data was transformed!")
            print("This could mean:")
            print("  - The data file is already in the expected format")
            print("  - The original Finnish Statistics format is not present")
            print("  - No matching regions were found")
            return None
            
        print(f"📊 Summary:")
        print(f"  - Total records: {len(transformed_df)}")
        print(f"  - Years: {transformed_df['Year'].min()} - {transformed_df['Year'].max()}")
        print(f"  - Industries: {transformed_df['Industry'].nunique()}")
        print(f"  - Regions: {transformed_df['Region'].nunique()}")
        print(f"  - Regions found: {sorted(transformed_df['Region'].unique())}")
        
        # Save the transformed data
        output_path = Path('../data/jobs_uusimaa_2016_2023_transformed_full.xlsx')
        transformed_df.to_excel(output_path, index=False)
        
        print(f"\n✅ Full transformed data saved to: {output_path}")
        
        return transformed_df
        
    except Exception as e:
        print(f"Error transforming data: {e}")
        import traceback
        traceback.print_exc()
        return None

def create_uusimaa_summary(transformed_df):
    """Create a summary for Uusimaa region only"""
    
    print(f"\n🏙️ Creating Uusimaa summary...")
    
    # Aggregate by year and industry (sum across all Uusimaa municipalities)
    uusimaa_summary = transformed_df.groupby(['Year', 'Industry'])['Jobs_in_Uusimaa'].sum().reset_index()
    
    # Clean industry names
    uusimaa_summary['Industry'] = uusimaa_summary['Industry'].str.strip()
    
    print(f"📊 Uusimaa summary:")
    print(f"  - Total records: {len(uusimaa_summary)}")
    print(f"  - Years: {uusimaa_summary['Year'].min()} - {uusimaa_summary['Year'].max()}")
    print(f"  - Industries: {uusimaa_summary['Industry'].nunique()}")
    
    # Show sample data
    print(f"\n📋 Sample of cleaned data:")
    print(uusimaa_summary.head(20).to_string(index=False))
    
    # Save Uusimaa summary
    output_path = Path('../data/jobs_uusimaa_2016_2023.xlsx')
    uusimaa_summary.to_excel(output_path, index=False)
    
    print(f"\n✅ Uusimaa summary saved to: {output_path}")
    
    return uusimaa_summary

if __name__ == "__main__":
    # Transform the data
    transformed_df = transform_finnish_data()
    
    if transformed_df is not None:
        # Create Uusimaa summary
        uusimaa_summary = create_uusimaa_summary(transformed_df)
        
        print(f"\n🎉 Data transformation completed successfully!")
        print(f"📊 Ready for processing with the analytics pipeline.")
    else:
        print(f"\nℹ️  No transformation needed or no data found.")
        print(f"📊 The data file may already be in the correct format for the pipeline.") 