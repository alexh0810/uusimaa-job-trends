# Uusimaa Job Market Analytics Pipeline (2016–2023)

A comprehensive data analytics pipeline for processing, analyzing, and visualizing job market data by industry in Uusimaa, Finland, from 2016 to 2023. This pipeline is specifically designed to work with Finnish Statistics data and provides insights into regional employment trends.

## 🎯 Project Overview

This pipeline processes real Finnish Statistics data to provide comprehensive analytics on job market trends in Uusimaa, Finland. It handles the complex structure of Finnish Statistics Excel files and transforms them into actionable insights.

### Key Features

- **Real Data Integration**: Works with actual Finnish Statistics data format
- **Comprehensive Analytics**: Yearly trends, industry analysis, growth metrics
- **Interactive Dashboard**: Streamlit-based web application
- **Data Quality Assurance**: Robust cleaning and validation
- **Reproducible Analysis**: Jupyter notebook for detailed exploration

## 📁 Project Structure

```
uusimaa-job-trends/
├── data/
│   └── jobs_uusimaa_2016_2023.xlsx          # Real Finnish Statistics data
├── scripts/
│   ├── process_jobs_data.py                  # Main data processing pipeline
│   ├── transform_finnish_data.py             # Finnish data transformer
│   └── create_sample_data.py                 # Sample data generator
├── dashboard/
│   └── app.py                               # Streamlit dashboard
├── notebooks/
│   └── eda.ipynb                           # Jupyter notebook for analysis
├── db/
│   └── jobs.db                             # SQLite database
├── requirements.txt                         # Python dependencies
├── test_pipeline.py                        # Test suite
├── demo_pipeline.py                        # Demo script
└── README.md                               # This file
```

## 🚀 Quick Start

### 1. Installation

```bash
# Clone the repository
git clone <repository-url>
cd uusimaa-job-trends

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Process Your Data

```bash
# Process the Finnish Statistics data
python scripts/process_jobs_data.py
```

### 3. Launch Interactive Dashboard

```bash
# Start the Streamlit dashboard
cd dashboard
streamlit run app.py
```

### 4. Run Analysis

```bash
# Open Jupyter notebook for detailed analysis
jupyter notebook notebooks/eda.ipynb
```

### Data Source

This pipeline uses official Finnish job market data from the [Finnish Open Data Portal](https://www.avoindata.fi/data/en_GB/dataset/tyopaikat-uudellamaalla-alueella-tyossakayvat-toimialan-tol-2008-mukaan).

**Dataset Details:**

- **Title**: Jobs in Uusimaa (area employed) by industry (TOL 2008) 31.12.2007-
- **Publisher**: Helsingin kaupunginkanslia (Helsinki City Office)
- **Maintainer**: [tilastotietokannat@hel.fi](mailto:tilastotietokannat@hel.fi)
- **Website**: [Helsinki City Statistics](https://kaupunkitieto.hel.fi/fi/helsingin-tilastotietokannat)
- **License**: Creative Commons Attribution 4.0 International License
- **Update Frequency**: Yearly
- **Last Modified**: 16.04.2025

**Geographical Coverage:**

- Helsinki, Espoo, Vantaa, Kauniainen
- Hyvinkää, Järvenpää, Kerava, Kirkkonummi, Mäntsälä
- Nurmijärvi, Pornainen, Sipoo, Tuusula, Vihti
- Raasepori, Loviisa, Porvoo

### Input Data (Finnish Statistics Format)

The pipeline expects Finnish Statistics Excel files with the following structure:

- **Years**: 2016-2023
- **Industries**: 22 Finnish industry classifications (A-X)
- **Regions**: Uusimaa municipalities
- **Data**: Job counts by year, industry, and region

### Transformed Data Format

```python
{
    'Year': int,           # 2016-2023
    'Industry': str,       # Finnish industry name
    'Jobs_in_Uusimaa': int # Job count
}
```

### Database Schema

```sql
CREATE TABLE jobs_uusimaa (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    year INTEGER NOT NULL,
    industry TEXT NOT NULL,
    jobs INTEGER NOT NULL,
    UNIQUE(year, industry)
);
```

## 🔧 Pipeline Components

### 1. Data Processing (`scripts/process_jobs_data.py`)

**Features:**

- Loads Finnish Statistics Excel data
- Handles complex Finnish data structure
- Cleans and validates data
- Stores in SQLite database
- Generates comprehensive analytics

**Usage:**

```bash
python scripts/process_jobs_data.py
```

**Output:**

- Database with cleaned data
- Analytics summary
- Yearly trends and top industries

### 2. Interactive Dashboard (`dashboard/app.py`)

**Features:**

- Real-time data filtering
- Interactive visualizations
- Key metrics display
- Multiple analysis views
- Export capabilities

**Usage:**

```bash
cd dashboard
streamlit run app.py
```

**Views:**

- Market Overview
- Industry Analysis
- Growth Trends
- Heatmap
- Data Explorer

### 3. Jupyter Notebook (`notebooks/eda.ipynb`)

**Features:**

- Detailed exploratory analysis
- Custom visualizations
- Statistical analysis
- Trend identification

**Usage:**

```bash
jupyter notebook notebooks/eda.ipynb
```

## 📈 Analytics & Insights

### Key Metrics

- **Total Jobs**: 227,825 (2016) → 265,560 (2023)
- **Growth Rate**: 16.6% over 8 years
- **Industries**: 22 Finnish industry categories
- **Years**: 2016-2023

### Top Industries (2023)

1. **Wholesale and Retail Trade**: 42,570 jobs
2. **Healthcare and Social Services**: 30,825 jobs
3. **Manufacturing**: 27,602 jobs

### Growth Trends

- **Healthcare**: Strong consistent growth
- **Manufacturing**: Steady recovery post-2020
- **Trade**: Stable with slight fluctuations

## 🧪 Testing

### Run Test Suite

```bash
python test_pipeline.py
```

**Tests Include:**

- Data loading and validation
- Data cleaning processes
- Database operations
- Analytics calculations
- Dashboard functionality
- Data quality checks

### Demo Pipeline

```bash
python demo_pipeline.py
```

Shows complete end-to-end pipeline execution with real data.

## 🔍 Data Quality

### Cleaning Processes

- **Null Value Removal**: Handles missing data
- **Duplicate Detection**: Removes duplicate records
- **Data Validation**: Ensures year range (2016-2023)
- **Industry Standardization**: Cleans Finnish industry names
- **Type Conversion**: Ensures proper data types

### Validation Checks

- Year range validation (2016-2023)
- Positive job counts
- Industry name consistency
- Data completeness

## 🎨 Visualizations

### Available Charts

1. **Line Charts**: Job trends over time
2. **Bar Charts**: Industry comparisons
3. **Heatmaps**: Jobs by industry and year
4. **Scatter Plots**: Growth vs. size analysis
5. **Interactive Filters**: Year range and industry selection

### Export Options

- PNG/SVG image export
- CSV data export
- Interactive HTML charts

## 🛠️ Customization

### Adding New Data

1. Place new Finnish Statistics Excel file in `data/`
2. Update file path in `scripts/process_jobs_data.py`
3. Run processing pipeline

### Modifying Analytics

- Edit SQL queries in `scripts/process_jobs_data.py`
- Add new metrics in `dashboard/app.py`
- Create custom visualizations in `notebooks/eda.ipynb`

### Database Schema Changes

- Modify table structure in `scripts/process_jobs_data.py`
- Update queries accordingly
- Re-run pipeline

## 🐛 Troubleshooting

### Common Issues

**1. File Not Found Error**

```bash
# Ensure you're in the project root directory
cd /path/to/uusimaa-job-trends
python scripts/process_jobs_data.py
```

**2. Module Not Found**

```bash
# Activate virtual environment
source venv/bin/activate
pip install -r requirements.txt
```

**3. Database Errors**

```bash
# Remove existing database and recreate
rm db/jobs.db
python scripts/process_jobs_data.py
```

**4. Dashboard Issues**

```bash
# Check Streamlit installation
pip install streamlit
streamlit --version
```

## 📋 Sample Output

### Analytics Summary

```
=== Uusimaa Job Market Analytics Summary ===
Total records processed: 176
Years covered: 2016 - 2023
Industries analyzed: 22

=== Yearly Job Totals ===
2016: 227,825 jobs
2017: 237,032 jobs
2018: 245,097 jobs
2019: 249,739 jobs
2020: 233,347 jobs
2021: 248,245 jobs
2022: 262,352 jobs
2023: 265,560 jobs
```

### Top Industries (2023)

```
1. Tukku- ja vähittäiskauppa: 42,570 jobs
2. Terveys- ja sosiaalipalvelut: 30,825 jobs
3. Teollisuus: 27,602 jobs
```

## 🤝 Contributing

### Development Setup

1. Fork the repository
2. Create feature branch
3. Make changes
4. Run tests: `python test_pipeline.py`
5. Submit pull request

### Code Standards

- Follow PEP 8 style guide
- Add docstrings to functions
- Include type hints
- Write unit tests for new features

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

### Getting Help

1. Check the troubleshooting section
2. Review test output for errors
3. Examine log files
4. Open an issue with detailed error information

### Documentation

- Code comments provide implementation details
- Test files show expected behavior
- Demo script demonstrates usage

## 🔮 Future Enhancements

### Planned Features

- **Forecasting Module**: ARIMA/regression models
- **Additional Data Sources**: More Finnish Statistics datasets
- **Advanced Visualizations**: 3D charts, network graphs
- **API Integration**: Real-time data updates
- **Export Options**: PDF reports, PowerPoint presentations

### Stretch Goals

- **Machine Learning**: Predictive analytics
- **Real-time Dashboard**: Live data updates
- **Multi-region Analysis**: Compare with other Finnish regions
- **Industry Deep-dive**: Detailed sector analysis

---

**Built with ❤️ for Finnish job market analytics**

_Last updated: July 2024_
