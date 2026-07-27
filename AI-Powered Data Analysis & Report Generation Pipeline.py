# -*- coding: utf-8 -*-
"""
## 1. Setup and Library Imports
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


"""## 2. Data Ingestion

For this demonstration, we will create a synthetic dataset to simulate data ingestion. In a real-world scenario, this step would involve reading data from various sources like CSV, databases, APIs, etc.

## 4. Data Analysis and Visualization

This section focuses on extracting meaningful insights from the data through statistical analysis and visualizing trends using interactive charts.
"""

# Basic Statistical Analysis
print("\nDescriptive Statistics for Sales:")
display(df['Sales'].describe())

print("\nSales by Product:")
display(df.groupby('Product')['Sales'].sum().sort_values(ascending=False))

print("\nSales by Region:")
display(df.groupby('Region')['Sales'].sum().sort_values(ascending=False))

# Visualization 1: Sales Trend over Time
plt.figure(figsize=(12, 6))
sns.lineplot(x='Date', y='Sales', data=df.resample('W', on='Date').sum().reset_index())
plt.title('Weekly Sales Trend Over Time')
plt.xlabel('Date')
plt.ylabel('Total Sales')
plt.grid(True)
plt.show()

# Visualization 2: Sales Distribution by Product
plt.figure(figsize=(10, 6))
sns.barplot(x='Product', y='Sales', data=df.groupby('Product')['Sales'].sum().reset_index())
plt.title('Total Sales by Product')
plt.xlabel('Product')
plt.ylabel('Total Sales')
plt.show()

# Visualization 3: Sales Distribution by Region
plt.figure(figsize=(10, 6))
sns.barplot(x='Region', y='Sales', data=df.groupby('Region')['Sales'].sum().reset_index())
plt.title('Total Sales by Region')
plt.xlabel('Region')
plt.ylabel('Total Sales')
plt.show()

"""## 5. AI-Assisted Report Generation

This section leverages Large Language Models (LLMs) to generate comprehensive, human-readable analytical reports from the processed data and insights. We'll use the Gemini API for this purpose.
"""

# Configure Gemini API
# It's recommended to store API keys securely (e.g., Colab Secrets)

import google.generativeai as genai
from google.colab import userdata
from google.colab.userdata import SecretNotFoundError

# To address the FutureWarning, switch to the new google.genai library
# import google.genai as genai

try:
    GEMINI_API_KEY = userdata.get('GEMINI_API_KEY')
    genai.configure(api_key=GEMINI_API_KEY)
    print("Gemini API configured successfully.")
except SecretNotFoundError:
    print("GEMINI_API_KEY not found in Colab Secrets. Please add it as instructed to proceed.")
    GEMINI_API_KEY = None
except Exception as e:
    print(f"Error configuring Gemini API: {e}")
    GEMINI_API_KEY = None

# Initialize the Generative Model
if GEMINI_API_KEY:
    model = genai.GenerativeModel('gemini-pro')
    print("Gemini model initialized.")
else:
    print("Gemini model not initialized due to missing API key.")

"""### Generate Report Content"""

if GEMINI_API_KEY:
    # Gather key insights from our analysis
    sales_desc = df['Sales'].describe().to_string()
    sales_by_product = df.groupby('Product')['Sales'].sum().sort_values(ascending=False).to_string()
    sales_by_region = df.groupby('Region')['Sales'].sum().sort_values(ascending=False).to_string()

    prompt = f"""Generate a comprehensive data analysis report based on the following insights. Focus on key findings, trends, and potential recommendations. The report should be professional and easy to understand.

Key Data Points:
- **Overall Sales Statistics**:
{sales_desc}

- **Sales by Product**:
{sales_by_product}

- **Sales by Region**:
{sales_by_region}

- **Visualizations show**:
  - Weekly Sales Trend: There is a fluctuating trend over time, showing peaks and troughs.
  - Sales by Product: Product D and B are the top performers, followed by C and A.
  - Sales by Region: Sales are distributed across regions, with some regions potentially outperforming others (details can be inferred from chart).

Structure the report with an Executive Summary, Detailed Findings (for each key data point), and Recommendations.
"""

    try:
        print("Generating report...")
        response = model.generate_content(prompt)
        generated_report = response.text
        print("Report generated successfully.")
        print("\n--- Generated Report ---")
        print(generated_report)
        print("\n------------------------")

    except Exception as e:
        generated_report = f"Error generating report: {e}"
        print(generated_report)
else:
    generated_report = "Skipping report generation due to missing Gemini API key."
    print(generated_report)

"""## 6. Conclusion

This concludes our AI-Powered Data Analysis & Report Generation Pipeline. We've covered data ingestion, preprocessing, statistical analysis, visualization, and finally, AI-assisted report generation. This modular approach allows for easy integration with various data sources and reporting formats, providing a powerful tool for automated insight extraction.
"""

# Simulate data ingestion by creating a dummy DataFrame
np.random.seed(42)
data = {
    'Date': pd.to_datetime(pd.date_range(start='2023-01-01', periods=100)),
    'Product': np.random.choice(['A', 'B', 'C', 'D'], 100),
    'Region': np.random.choice(['North', 'South', 'East', 'West'], 100),
    'Sales': np.random.randint(100, 1000, 100) + np.random.randn(100) * 50,
    'Units_Sold': np.random.randint(10, 100, 100),
    'Cost_of_Goods': np.random.randint(50, 500, 100) + np.random.randn(100) * 30
}
df = pd.DataFrame(data)

# Introduce some missing values for demonstration of preprocessing
df.loc[np.random.choice(df.index, 5, replace=False), 'Sales'] = np.nan
df.loc[np.random.choice(df.index, 3, replace=False), 'Region'] = np.nan

print("Original DataFrame head:")
display(df.head())
print("\nDataFrame Info:")
df.info()

"""## 3. Data Preprocessing

This section handles data cleaning and preparation, including addressing missing values and creating new features for better analysis.
"""

# Handle missing values
# For 'Sales', we can fill missing values with the mean or median
df['Sales'] = df['Sales'].fillna(df['Sales'].mean())

# For 'Region', we can fill missing values with a placeholder like 'Unknown' or the mode
df['Region'] = df['Region'].fillna('Unknown')

# Feature Engineering: Extracting time-based features from 'Date'
df['Year'] = df['Date'].dt.year
df['Month'] = df['Date'].dt.month
df['Day_of_Week'] = df['Date'].dt.dayofweek # Monday=0, Sunday=6
df['Quarter'] = df['Date'].dt.quarter

print("DataFrame head after preprocessing:")
display(df.head())
print("\nDataFrame Info after preprocessing:")
df.info()

# Execute API configuration after user has set the key
# This cell was previously modified and now needs re-execution.

# Configure Gemini API
# It's recommended to store API keys securely (e.g., Colab Secrets)

import google.generativeai as genai
from google.colab import userdata
from google.colab.userdata import SecretNotFoundError

# To address the FutureWarning, switch to the new google.genai library
# import google.genai as genai

try:
    GEMINI_API_KEY = userdata.get('GEMINI_API_KEY')
    genai.configure(api_key=GEMINI_API_KEY)
    print("Gemini API configured successfully.")
except SecretNotFoundError:
    print("GEMINI_API_KEY not found in Colab Secrets. Please add it as instructed to proceed.")
    GEMINI_API_KEY = None
except Exception as e:
    print(f"Error configuring Gemini API: {e}")
    GEMINI_API_KEY = None

# Initialize the Generative Model
if GEMINI_API_KEY:
    model = genai.GenerativeModel('gemini-pro')
    print("Gemini model initialized.")
else:
    print(
        "Gemini model not initialized due to missing API key. Report generation will be skipped."
    )

# Execute report generation after API configuration
# This cell failed previously due to missing API key

if 'GEMINI_API_KEY' in globals() and GEMINI_API_KEY:
    # Gather key insights from our analysis
    sales_desc = df['Sales'].describe().to_string()
    sales_by_product = df.groupby('Product')['Sales'].sum().sort_values(ascending=False).to_string()
    sales_by_region = df.groupby('Region')['Sales'].sum().sort_values(ascending=False).to_string()

    prompt = f"""Generate a comprehensive data analysis report based on the following insights. Focus on key findings, trends, and potential recommendations. The report should be professional and easy to understand.

Key Data Points:
- **Overall Sales Statistics**:
{sales_desc}

- **Sales by Product**:
{sales_by_product}

- **Sales by Region**:
{sales_by_region}

- **Visualizations show**:
  - Weekly Sales Trend: There is a fluctuating trend over time, showing peaks and troughs.
  - Sales by Product: Product D and B are the top performers, followed by C and A.
  - Sales by Region: Sales are distributed across regions, with some regions potentially outperforming others (details can be inferred from chart).

Structure the report with an Executive Summary, Detailed Findings (for each key data point), and Recommendations.
"""

    try:
        print("Generating report...")
        response = model.generate_content(prompt)
        generated_report = response.text
        print("Report generated successfully.")
        print("\n--- Generated Report ---")
        print(generated_report)
        print("\n------------------------")

    except Exception as e:
        generated_report = f"Error generating report: {e}"
        print(generated_report)
else:
    generated_report = "Skipping report generation because GEMINI_API_KEY was not set or model not initialized."
    print(generated_report)