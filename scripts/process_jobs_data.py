#!/usr/bin/env python3
"""
Uusimaa Job Market Analytics Pipeline
Data Processing Script

This script handles:
- Loading Excel job market data
- Data cleaning and validation
- Database creation and data insertion
- Basic data analysis queries
"""

import pandas as pd
import sqlite3
import os
import sys
from pathlib import Path
import logging
from typing import Dict, List, Tuple
import numpy as np

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

class UusimaaJobProcessor:
    """Main class for processing Uusimaa job market data"""
    
    def __init__(self, data_path: str = "data/jobs_uusimaa_2016_2023.xlsx", 
                 db_path: str = "db/jobs.db"):
        """
        Initialize the processor
        
        Args:
            data_path: Path to the Excel file
            db_path: Path to the SQLite database
        """
        self.data_path = Path(data_path)
        self.db_path = Path(db_path)
        self.conn = None
        self.df = None
        
    def load_data(self) -> pd.DataFrame:
        """
        Load data from Excel file
        
        Returns:
            DataFrame with job market data
        """
        try:
            logger.info(f"Loading data from {self.data_path}")
            self.df = pd.read_excel(self.data_path)
            logger.info(f"Loaded {len(self.df)} records with columns: {list(self.df.columns)}")
            return self.df
        except FileNotFoundError:
            logger.error(f"Excel file not found at {self.data_path}")
            raise
        except Exception as e:
            logger.error(f"Error loading data: {e}")
            raise
    
    def clean_data(self) -> pd.DataFrame:
        """
        Clean and validate the data
        
        Returns:
            Cleaned DataFrame
        """
        if self.df is None:
            raise ValueError("Data not loaded. Call load_data() first.")
        
        logger.info("Starting data cleaning process...")
        
        # Remove null records
        initial_count = len(self.df)
        self.df = self.df.dropna()
        logger.info(f"Removed {initial_count - len(self.df)} null records")
        
        # Standardize column names
        self.df.columns = [col.strip().lower().replace(' ', '_') for col in self.df.columns]
        
        # Ensure expected columns exist
        expected_columns = ['year', 'industry', 'jobs_in_uusimaa']
        missing_columns = [col for col in expected_columns if col not in self.df.columns]
        if missing_columns:
            raise ValueError(f"Missing expected columns: {missing_columns}")
        
        # Clean and validate year column
        self.df['year'] = pd.to_numeric(self.df['year'], errors='coerce')
        self.df = self.df.dropna(subset=['year'])
        self.df['year'] = self.df['year'].astype(int)
        
        # Validate year range (2016-2023)
        invalid_years = self.df[~self.df['year'].between(2016, 2023)]
        if len(invalid_years) > 0:
            logger.warning(f"Found {len(invalid_years)} records with invalid years: {invalid_years['year'].unique()}")
            self.df = self.df[self.df['year'].between(2016, 2023)]
        
        # Clean and validate jobs column
        self.df['jobs_in_uusimaa'] = pd.to_numeric(self.df['jobs_in_uusimaa'], errors='coerce')
        self.df = self.df.dropna(subset=['jobs_in_uusimaa'])
        self.df['jobs_in_uusimaa'] = self.df['jobs_in_uusimaa'].astype(int)
        
        # Standardize industry names
        self.df['industry'] = self.df['industry'].str.strip().str.title()
        
        # Remove duplicate records
        initial_count = len(self.df)
        self.df = self.df.drop_duplicates(subset=['year', 'industry'])
        logger.info(f"Removed {initial_count - len(self.df)} duplicate records")
        
        logger.info(f"Data cleaning complete. Final dataset: {len(self.df)} records")
        return self.df
    
    def create_database(self):
        """Create SQLite database and tables"""
        try:
            # Ensure db directory exists
            self.db_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Create connection
            self.conn = sqlite3.connect(self.db_path)
            logger.info(f"Created database at {self.db_path}")
            
            # Create table
            create_table_sql = """
            CREATE TABLE IF NOT EXISTS jobs_uusimaa (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                year INTEGER NOT NULL,
                industry TEXT NOT NULL,
                jobs INTEGER NOT NULL,
                UNIQUE(year, industry)
            )
            """
            
            cursor = self.conn.cursor()
            cursor.execute(create_table_sql)
            self.conn.commit()
            logger.info("Created jobs_uusimaa table")
            
        except Exception as e:
            logger.error(f"Error creating database: {e}")
            raise
    
    def insert_data(self):
        """Insert cleaned data into database"""
        if self.df is None:
            raise ValueError("No data to insert. Call clean_data() first.")
        
        if self.conn is None:
            raise ValueError("Database not created. Call create_database() first.")
        
        try:
            # Clear existing data
            cursor = self.conn.cursor()
            cursor.execute("DELETE FROM jobs_uusimaa")
            
            # Insert new data
            data_to_insert = self.df[['year', 'industry', 'jobs_in_uusimaa']].values
            cursor.executemany(
                "INSERT INTO jobs_uusimaa (year, industry, jobs) VALUES (?, ?, ?)",
                data_to_insert
            )
            
            self.conn.commit()
            logger.info(f"Inserted {len(self.df)} records into database")
            
        except Exception as e:
            logger.error(f"Error inserting data: {e}")
            raise
    
    def get_basic_analytics(self) -> Dict:
        """Get basic analytics from the data"""
        if self.conn is None:
            raise ValueError("Database not connected. Call create_database() first.")
        
        analytics = {}
        
        # Total jobs by year
        query = """
        SELECT year, SUM(jobs) as total_jobs
        FROM jobs_uusimaa
        GROUP BY year
        ORDER BY year
        """
        analytics['yearly_totals'] = pd.read_sql_query(query, self.conn)
        
        # Top 3 industries by year
        query = """
        SELECT year, industry, jobs,
               ROW_NUMBER() OVER (PARTITION BY year ORDER BY jobs DESC) as rank
        FROM jobs_uusimaa
        """
        yearly_ranks = pd.read_sql_query(query, self.conn)
        analytics['top_industries_by_year'] = yearly_ranks[yearly_ranks['rank'] <= 3]
        
        # Industry growth analysis
        query = """
        WITH yearly_totals AS (
            SELECT year, SUM(jobs) as total_jobs
            FROM jobs_uusimaa
            GROUP BY year
        ),
        growth AS (
            SELECT 
                year,
                total_jobs,
                LAG(total_jobs) OVER (ORDER BY year) as prev_year_jobs,
                ((total_jobs - LAG(total_jobs) OVER (ORDER BY year)) / 
                 LAG(total_jobs) OVER (ORDER BY year) * 100) as growth_pct
            FROM yearly_totals
        )
        SELECT * FROM growth WHERE year > 2016
        """
        analytics['growth_analysis'] = pd.read_sql_query(query, self.conn)
        
        return analytics
    
    def close_connection(self):
        """Close database connection"""
        if self.conn:
            self.conn.close()
            logger.info("Database connection closed")
    
    def run_pipeline(self) -> Dict:
        """
        Run the complete data processing pipeline
        
        Returns:
            Dictionary with basic analytics results
        """
        try:
            logger.info("Starting Uusimaa Job Market Analytics Pipeline")
            
            # Load data
            self.load_data()
            
            # Clean data
            self.clean_data()
            
            # Create database
            self.create_database()
            
            # Insert data
            self.insert_data()
            
            # Get analytics
            analytics = self.get_basic_analytics()
            
            logger.info("Pipeline completed successfully")
            return analytics
            
        except Exception as e:
            logger.error(f"Pipeline failed: {e}")
            raise
        finally:
            self.close_connection()


def main():
    """Main function to run the pipeline"""
    try:
        processor = UusimaaJobProcessor()
        analytics = processor.run_pipeline()
        
        print("\n=== Uusimaa Job Market Analytics Summary ===")
        print(f"Total records processed: {len(processor.df)}")
        print(f"Years covered: {processor.df['year'].min()} - {processor.df['year'].max()}")
        print(f"Industries analyzed: {processor.df['industry'].nunique()}")
        
        print("\n=== Yearly Job Totals ===")
        print(analytics['yearly_totals'].to_string(index=False))
        
        print("\n=== Top 3 Industries by Year ===")
        for year in sorted(processor.df['year'].unique()):
            year_data = analytics['top_industries_by_year'][
                analytics['top_industries_by_year']['year'] == year
            ]
            print(f"\n{year}:")
            for _, row in year_data.iterrows():
                print(f"  {row['rank']}. {row['industry']}: {row['jobs']:,} jobs")
        
        print("\n=== Growth Analysis ===")
        print(analytics['growth_analysis'].to_string(index=False))
        
    except Exception as e:
        logger.error(f"Pipeline execution failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
