
# 📊 Multi-Brand Marketing Campaign Analytics

## Project Overview

This project analyses marketing campaign performance across **Nykaa, Purplle, and Tira** using data analysis and machine learning.

The project focuses on understanding campaign performance, identifying important marketing KPIs, predicting campaign revenue, and classifying campaigns as Profit or Loss.

The complete workflow includes:

- Data collection and integration
- Data cleaning and preprocessing
- Financial data validation and correction
- Feature engineering
- Exploratory Data Analysis (EDA)
- Revenue prediction using regression
- Profit/Loss classification
- Model evaluation
- Model saving using Joblib
- Interactive Streamlit dashboard
- Business KPI analysis and recommendations

The final application provides an end-to-end workflow from raw marketing campaign data to business-focused machine learning predictions.

## 🎯 Project Objectives

The main objectives of this project are:

- Analyse marketing campaign performance across Nykaa, Purplle, and Tira.
- Clean and combine multiple campaign datasets into a single analytical dataset.
- Identify important marketing KPIs such as CTR, Lead Rate, Conversion Rate, Revenue, ROI, and Acquisition Cost.
- Compare campaign performance across brands, campaign types, and marketing channels.
- Build a machine learning regression model to predict campaign Revenue.
- Build a classification model to identify Profit/Loss campaign outcomes.
- Evaluate the models using appropriate regression and classification metrics.
- Develop an interactive Streamlit dashboard for campaign analysis and predictions.
- Convert machine learning outputs into useful business insights and recommendations.

## 📁 Dataset Description

The project uses marketing campaign datasets from three beauty brands:

- Nykaa
- Purplle
- Tira

The three datasets were cleaned and combined into a single dataset containing **166,665 campaign records**.

### Key Dataset Features

The campaign data includes:

- Campaign ID
- Campaign Type
- Target Audience
- Duration
- Marketing Channel
- Impressions
- Clicks
- Leads
- Conversions
- Revenue
- Acquisition Cost
- ROI
- Language
- Engagement Score
- Customer Segment
- Date
- Brand

### Engineered Features

Additional features were created to improve analysis and machine learning:

- **CTR (Click-Through Rate)**
- **Lead Rate**
- **Conversion Rate**
- **Total Acquisition Cost**
- Multi-label marketing channel features
- Revenue/ROI interaction features

## 🧹 Data Cleaning & Preprocessing

The three brand datasets were cleaned and prepared before machine learning.

### Data Cleaning Steps

- Combined Nykaa, Purplle, and Tira campaign datasets.
- Added a Brand column to identify each campaign source.
- Checked and handled missing values.
- Checked duplicate records.
- Corrected data types.
- Converted the Date column into datetime format.
- Handled missing Campaign IDs while maintaining unique identifiers.
- Encoded categorical features for machine learning.
- Converted multi-channel campaign information into separate binary channel features.

### Financial Data Validation

During preprocessing, the relationship between Revenue, Conversions, Acquisition Cost, and ROI was investigated.

The analysis identified the relationship:

**Total Acquisition Cost = Acquisition Cost × Conversions**

and:

**ROI = (Revenue - Total Acquisition Cost) / Total Acquisition Cost**

For rows containing exactly one missing financial value, the missing value was reconstructed using this relationship instead of independently filling it with the median.

Rows with multiple missing financial values were handled separately using median-based imputation.

This improved the consistency of the financial variables used in the final machine learning workflow.

## 📊 Exploratory Data Analysis

Exploratory Data Analysis was performed to understand campaign performance across brands, campaign types, marketing channels, and customer segments.

The EDA included:

- Brand-wise campaign comparison
- Average Revenue by Brand
- Average ROI by Brand
- Campaign Type performance
- Marketing Channel performance
- Profit/Loss distribution
- Correlation analysis
- Conversions vs Revenue analysis
- Revenue vs ROI analysis
- Marketing funnel performance

## 💡 Key Business Insights

- Nykaa recorded the highest average campaign Revenue and ROI, although the differences between the three brands were relatively small.
- Paid Ads showed strong average Revenue and ROI performance among campaign types.
- Social Media produced the highest average Conversions.
- Influencer campaigns showed strong CTR performance.
- Instagram generated strong average Revenue among the analysed marketing channels.
- Conversions showed a strong relationship with Revenue and were an important Revenue driver.
- Acquisition Cost played an important role in campaign profitability.
- Maintaining consistency among Revenue, Conversions, Acquisition Cost, and ROI significantly improved the quality of the Revenue prediction model.

## 🤖 Machine Learning Models

Two machine learning tasks were developed in this project:

### 1. Revenue Prediction - Regression

Several regression approaches were explored and compared during model development.

The final selected model was a **Regularised Random Forest Regressor**.

#### Final Regression Performance

- Training R²: **99.67%**
- Test R²: **99.32%**
- MAE: **₹8,550.98**
- RMSE: **₹39,977.12**

The project requirement of **R² ≥ 95%** was successfully achieved.

> **Note:** The Revenue model is ROI-assisted because ROI is included among the model features.

---

### 2. Profit/Loss Prediction - Classification

Classification models were evaluated for identifying whether a campaign would be classified as Profit or Loss.

The final selected model was a **Random Forest Classifier**.

#### Final Classification Performance

- Accuracy: **97.98%**
- Precision: **99.63%**
- Recall: **97.72%**
- F1 Score: **98.66%**

The project requirement of **classification accuracy ≥ 95%** was successfully achieved.

> **Note:** ROI is excluded from the classification features. Actual Revenue is included, so the selected classifier is an **outcome-aware profitability classifier** rather than a pre-campaign profitability predictor.


## 🌐 Streamlit Application

An interactive Streamlit dashboard was developed to provide campaign-level predictions and business insights.

### Application Features

- Brand, Campaign Type, Target Audience and Customer Segment selection
- Multi-channel marketing selection
- Campaign metric inputs
- Input validation
- Automatic feature engineering
- Revenue prediction
- Profit/Loss classification
- Prediction confidence
- Business KPI Summary
- Marketing Funnel Performance
- Business Interpretation
- Model performance information
- End-to-End Machine Learning Pipeline overview

### Dashboard KPIs

The application displays:

- Predicted Revenue
- Campaign Profit/Loss Status
- Prediction Confidence
- Total Acquisition Cost
- CTR
- Lead Rate
- Conversion Rate

## 🔄 End-to-End Machine Learning Pipeline

The complete project workflow is:

**Raw Campaign Data**  
↓  
**Data Cleaning & Integration**  
↓  
**Financial Data Validation & Correction**  
↓  
**Feature Engineering**  
↓  
**Exploratory Data Analysis**  
↓  
**Regression & Classification Modelling**  
↓  
**Model Evaluation & Selection**  
↓  
**Model Saving with Joblib**  
↓  
**Streamlit Application**  
↓  
**Campaign Prediction, KPIs & Business Interpretation**

## 💼 Business Recommendations

Based on the campaign analysis and machine learning results:

- Prioritise **Paid Ads** for campaigns focused on Revenue and ROI performance.
- Use **Instagram and Email** strategically because these channels showed strong Revenue performance.
- Focus on improving **Conversions**, as conversion performance is an important Revenue driver.
- Monitor and optimise **Acquisition Cost** to improve campaign profitability.
- Improve the complete marketing funnel from **Impressions → Clicks → Leads → Conversions**.
- Use the Revenue prediction model to support campaign performance analysis and planning.
- Use the Profit/Loss classifier to evaluate campaign profitability when actual Revenue information is available.
- Maintain consistent financial data quality across Revenue, Conversions, Acquisition Cost, and ROI.


## 🚀 How to Run the Project

### 1. Create and activate a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1

2. Install the required packages
PowerShell
python -m pip install -r requirements.txt

3. Run the Streamlit application
PowerShell
python -m streamlit run app.py

4. Open the application

After Streamlit starts, open the Local URL displayed in the terminal.

Application Workflow
Select campaign settings from the sidebar.
Enter the campaign metrics.
Select at least one marketing channel.
Click Analyse Campaign.
Review the Revenue prediction.
Review the Profit/Loss classification and confidence.
Review the marketing funnel KPIs.
Review the generated business interpretation.

Press **Ctrl + S**.

After this, your README is almost finished. The next section should be the **Project Structure + Conclusion**, and then we can move to the final notebook/folder cleanup.