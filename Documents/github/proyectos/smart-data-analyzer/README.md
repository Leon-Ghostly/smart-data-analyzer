# Smart Data Analyzer (Python Automation Tool)

Automated CSV data analysis tool built with Python and Pandas.

This script cleans data, detects key columns automatically, generates summaries, and creates charts — all in one click.

Designed for freelancers, businesses, and non-technical users.

---

## Features

✔ Automatic data cleaning  
✔ Smart column detection (works with different dataset structures)  
✔ Top 10 results generation  
✔ CSV summary export  
✔ Automatic chart creation  
✔ One-click execution (no Python knowledge required)  

---

## Supported Data

The script automatically detects columns like:

- Country / País / Region
- Sales / Revenue / Confirmed / Amount / Total

So it works with:

✅ COVID datasets  
✅ Sales reports  
✅ Business data  
✅ Custom CSV files  

---

## How to Use (Non-Technical Users)

1. Install Python  
2. Install dependencies:

```bash
pip install -r requirements.txt

3.Drag & drop your CSV file into:
run_analysis.bat

Done.

The results will be generated automatically inside the output folder.

Generated Outputs

The tool creates:

Cleaned dataset

Summary by main category

Top 10 results

Chart (PNG)

All files are timestamped.

Example Use Cases

Sales performance report

Market data analysis

Country-based metrics

Business KPIs

Large CSV quick insights

Tech Stack

Python

Pandas

Matplotlib

## Project Structure
smart-data-analyzer/
│
├── analyzer.py
├── requirements.txt
├── run_analysis.bat
├── README.md
│
├── data/
└── output/

## Author

Python Data Analyst focused on:

Data cleaning

Process automation

Business data insights