#!/usr/bin/env python3
"""
Uusimaa Job Market Analytics Pipeline - Demo Script
Demonstrates the complete pipeline with sample outputs
"""

import pandas as pd
import sqlite3
from pathlib import Path
import sys

def demo_pipeline():
    """Demonstrate the complete pipeline"""
    
    print("=" * 60)
    print("Uusimaa Job Market Analytics Pipeline - Demo")
    print("=" * 60)
    
    # Step 1: Create sample data
    print("\n📊 Step 1: Creating sample data...")
    try:
        from scripts.create_sample_data import create_sample_data
        df = create_sample_data()
        print(f"✓ Created sample data with {len(df)} records")
        print(f"  - Years: {df['Year'].min()} - {df['Year'].max()}")
        print(f"  - Industries: {df['Industry'].nunique()}")
        print(f"  - Missing values: {df.isnull().sum().sum()}")
    except Exception as e:
        print(f"✗ Failed to create sample data: {e}")
        return
    
    # Step 2: Process data
    print("\n🔧 Step 2: Processing data...")
    try:
        from scripts.process_jobs_data import UusimaaJobProcessor
        processor = UusimaaJobProcessor(data_path="data/jobs_uusimaa_2016_2023.xlsx")
        analytics = processor.run_pipeline()
        print("✓ Data processing completed successfully")
    except Exception as e:
        print(f"✗ Failed to process data: {e}")
        return
    
    # Step 3: Show database contents
    print("\n🗄️ Step 3: Database contents...")
    try:
        conn = sqlite3.connect('db/jobs.db')
        df_db = pd.read_sql_query("SELECT * FROM jobs_uusimaa", conn)
        conn.close()
        
        print(f"✓ Database contains {len(df_db)} records")
        print(f"  - Years: {df_db['year'].min()} - {df_db['year'].max()}")
        print(f"  - Industries: {df_db['industry'].nunique()}")
        
        # Show sample data
        print("\nSample data from database:")
        print(df_db.head(10).to_string(index=False))
        
    except Exception as e:
        print(f"✗ Failed to read database: {e}")
        return
    
    # Step 4: Show analytics results
    print("\n📈 Step 4: Analytics results...")
    try:
        # Yearly totals
        print("\nYearly Job Totals:")
        print(analytics['yearly_totals'].to_string(index=False))
        
        # Top industries by year
        print("\nTop 3 Industries by Year:")
        for year in sorted(df_db['year'].unique()):
            year_data = analytics['top_industries_by_year'][
                analytics['top_industries_by_year']['year'] == year
            ]
            print(f"\n{year}:")
            for _, row in year_data.iterrows():
                print(f"  {row['rank']}. {row['industry']}: {row['jobs']:,} jobs")
        
        # Growth analysis
        print("\nGrowth Analysis:")
        print(analytics['growth_analysis'].to_string(index=False))
        
    except Exception as e:
        print(f"✗ Failed to show analytics: {e}")
        return
    
    # Step 5: Show key insights
    print("\n💡 Step 5: Key insights...")
    try:
        # Calculate key metrics
        yearly_totals = df_db.groupby('year')['jobs'].sum()
        total_growth = ((yearly_totals.iloc[-1] / yearly_totals.iloc[0]) - 1) * 100
        
        industry_totals = df_db.groupby('industry')['jobs'].sum().sort_values(ascending=False)
        largest_industry = industry_totals.index[0]
        
        # Industry growth analysis
        industry_growth = df_db.groupby('industry').agg({
            'jobs': ['first', 'last']
        }).round(0)
        industry_growth.columns = ['jobs_2016', 'jobs_2023']
        industry_growth['growth_pct'] = ((industry_growth['jobs_2023'] / industry_growth['jobs_2016']) - 1) * 100
        fastest_growing = industry_growth.sort_values('growth_pct', ascending=False).iloc[0]
        
        print(f"📊 Overall Market Growth: {total_growth:.1f}% from 2016 to 2023")
        print(f"🏭 Largest Industry: {largest_industry} with {industry_totals.iloc[0]:,.0f} total jobs")
        print(f"🚀 Fastest Growing: {fastest_growing.name} with {fastest_growing['growth_pct']:.1f}% growth")
        print(f"📅 Years Analyzed: {df_db['year'].min()} - {df_db['year'].max()}")
        print(f"🏢 Industries Tracked: {df_db['industry'].nunique()}")
        
    except Exception as e:
        print(f"✗ Failed to calculate insights: {e}")
        return
    
    # Step 6: Show available tools
    print("\n🛠️ Step 6: Available tools...")
    print("✓ Data Processing Pipeline: scripts/process_jobs_data.py")
    print("✓ Interactive Dashboard: dashboard/app.py")
    print("✓ Jupyter Notebook: notebooks/eda.ipynb")
    print("✓ Test Suite: test_pipeline.py")
    
    print("\n🚀 Next steps:")
    print("1. Run 'cd dashboard && streamlit run app.py' to launch interactive dashboard")
    print("2. Open 'notebooks/eda.ipynb' for detailed analysis")
    print("3. Run 'python test_pipeline.py' to verify all components")
    
    print("\n" + "=" * 60)
    print("🎉 Pipeline demonstration completed successfully!")
    print("=" * 60)

if __name__ == "__main__":
    demo_pipeline() 