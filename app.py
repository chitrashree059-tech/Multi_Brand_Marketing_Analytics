import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Marketing Campaign Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Multi-Brand Marketing Campaign Analytics")

st.write(
    "Revenue prediction and campaign profitability analysis "
    "for Nykaa, Purplle and Tira."
)

st.caption(
    "AI-powered campaign decision-support dashboard for "
    "revenue forecasting and profitability analysis."
)
# Load models
revenue_model = joblib.load("final_revenue_model.pkl")
classification_model = joblib.load("final_classification_model.pkl")

# Load model feature lists
revenue_features = joblib.load("revenue_model_features.pkl")
classification_features = joblib.load(
    "classification_model_features.pkl"
)

# -----------------------------
# Sidebar - Campaign Settings
# -----------------------------

with st.sidebar:
    st.header("Campaign Settings")

    brand = st.selectbox(
        "Brand",
        ["Nykaa", "Purplle", "Tira"]
    )

    campaign_type = st.selectbox(
        "Campaign Type",
        [
            "Email",
            "Influencer",
            "Paid Ads",
            "SEO",
            "Social Media"
        ]
    )

    target_audience = st.selectbox(
        "Target Audience",
        [
            "College Students",
            "Premium Shoppers",
            "Tier 2 City Customers",
            "Working Women",
            "Youth"
        ]
    )

    language = st.selectbox(
        "Language",
        [
            "Bengali",
            "English",
            "Hindi",
            "Tamil"
        ]
    )

    customer_segment = st.selectbox(
        "Customer Segment",
        [
            "College Students",
            "Premium Shoppers",
            "Tier 2 City Customers",
            "Working Women",
            "Youth"
        ]
    )

    channels = st.multiselect(
        "Marketing Channels",
        [
            "Email",
            "Facebook",
            "Google",
            "Instagram",
            "WhatsApp",
            "YouTube"
        ]
    )

# -----------------------------
# Campaign Metrics Form
# -----------------------------

st.header("Campaign Metrics")

with st.form("campaign_form"):

    col1, col2 = st.columns(2)

    with col1:
        duration = st.number_input(
            "Duration (Days)",
            min_value=1,
            value=15
        )

        impressions = st.number_input(
            "Impressions",
            min_value=1,
            value=50000
        )

        clicks = st.number_input(
            "Clicks",
            min_value=0,
            value=5000
        )

        leads = st.number_input(
            "Leads",
            min_value=0,
            value=2000
        )

    with col2:
        conversions = st.number_input(
            "Conversions",
            min_value=1,
            value=1000
        )

        acquisition_cost = st.number_input(
            "Acquisition Cost",
            min_value=0.01,
            value=200.0
        )

        engagement_score = st.number_input(
            "Engagement Score",
            min_value=0.0,
            value=15.0
        )

        expected_roi = st.number_input(
        "Expected ROI",
        min_value=-1.0,
        value=2.0,
        step=0.1,
        help="Required by the ROI-assisted Revenue prediction model."
    )


        revenue = st.number_input(
            "Actual Revenue",
            min_value=0.0,
            value=500000.0,
            help="Used by the outcome-aware Profit/Loss classification model."
        )

    submitted = st.form_submit_button(
        "Analyse Campaign",
        use_container_width=True
    )

# -----------------------------
# Input Validation and Feature Engineering
# -----------------------------

if submitted:

    # Validate the marketing funnel
    if clicks > impressions:
        st.error(
            "Clicks cannot be greater than Impressions."
        )

    elif leads > clicks:
        st.error(
            "Leads cannot be greater than Clicks."
        )

    elif conversions > leads:
        st.error(
            "Conversions cannot be greater than Leads."
        )

    elif len(channels) == 0:
        st.error(
            "Please select at least one marketing channel."
        )

    else:
        # Calculate engineered features
        ctr = (clicks / impressions) * 100

        lead_rate = (
            (leads / clicks) * 100
            if clicks > 0 else 0
        )

        conversion_rate = (
            (conversions / leads) * 100
            if leads > 0 else 0
        )

        total_acquisition_cost = (
            acquisition_cost * conversions
        )

        conversions_x_roi = (
            conversions * expected_roi
        )

        conversions_div_acquisition_cost = (
            conversions / acquisition_cost
        )

        roi_div_acquisition_cost = (
            expected_roi / acquisition_cost
        )

        # Prepare Revenue Model Input

        revenue_input = pd.DataFrame(
            0.0,
            index=[0],
            columns=revenue_features
        )

        revenue_values = {
            "Duration": duration,
            "Impressions": impressions,
            "Clicks": clicks,
            "Leads": leads,
            "Conversions": conversions,
            "Acquisition_Cost": acquisition_cost,
            "ROI": expected_roi,
            "Engagement_Score": engagement_score,
            "CTR": ctr,
            "Lead_Rate": lead_rate,
            "Conversion_Rate": conversion_rate,
            "Conversions_x_ROI": conversions_x_roi,
            "Conversions_div_Acquisition_Cost":
                conversions_div_acquisition_cost,
            "ROI_div_Acquisition_Cost":
                roi_div_acquisition_cost
        }

        for feature, value in revenue_values.items():
            if feature in revenue_input.columns:
                revenue_input.loc[0, feature] = value

        # Channel Encoding

        all_channels = [
            "Email",
            "Facebook",
            "Google",
            "Instagram",
            "WhatsApp",
            "YouTube"
        ]

        for channel in all_channels:
            if channel in revenue_input.columns:
                revenue_input.loc[0, channel] = (
                    1 if channel in channels else 0
                )
        # Categorical Encoding

        dummy_columns = [
            f"Campaign_Type_{campaign_type}",
            f"Target_Audience_{target_audience}",
            f"Language_{language}",
            f"Customer_Segment_{customer_segment}",
            f"Brand_{brand}"
        ]

        for column in dummy_columns:
            if column in revenue_input.columns:
                revenue_input.loc[0, column] = 1

        # Match the exact feature order used during training
        revenue_input = revenue_input[revenue_features]

        # -----------------------------
        # Predict Revenue
        # -----------------------------

        predicted_revenue = revenue_model.predict(
            revenue_input
        )[0]

        # -----------------------------
        # Prepare Classification Model Input
        # -----------------------------

        classification_input = pd.DataFrame(
            0.0,
            index=[0],
            columns=classification_features
        )

        classification_values = {
            "Duration": duration,
            "Impressions": impressions,
            "Clicks": clicks,
            "Leads": leads,
            "Conversions": conversions,
            "Revenue": revenue,
            "Acquisition_Cost": acquisition_cost,
            "Engagement_Score": engagement_score,
            "CTR": ctr,
            "Lead_Rate": lead_rate,
            "Conversion_Rate": conversion_rate,
            "Total_Acquisition_Cost": total_acquisition_cost
        }

        for feature, value in classification_values.items():
            if feature in classification_input.columns:
                classification_input.loc[0, feature] = value

        # Classification Channel Encoding
        for channel in all_channels:
            if channel in classification_input.columns:
                classification_input.loc[0, channel] = (
                    1 if channel in channels else 0
                )

        # Classification Categorical Encoding
        for column in dummy_columns:
            if column in classification_input.columns:
                classification_input.loc[0, column] = 1

        # Match exact classification feature order
        classification_input = classification_input[
            classification_features
        ]
        # Predict Profit / Loss
        profit_prediction = classification_model.predict(
            classification_input
        )[0]

        # Calculate prediction probability
        profit_probability = classification_model.predict_proba(
            classification_input
        )[0]

        confidence = max(profit_probability) * 100

        # Calculate ROI using actual revenue and total acquisition cost
        calculated_roi = (
            revenue / total_acquisition_cost
        ) - 1

        # Determine actual business Profit / Loss status
        if calculated_roi > 0:
            business_status = "✅ PROFIT"
        else:
            business_status = "❌ LOSS"

        # -----------------------------
        # Business KPI Summary
        # -----------------------------

        st.divider()
        st.subheader("📊 Business KPI Summary")

        kpi1, kpi2, kpi3, kpi4, kpi5 = st.columns(5)

        with kpi1:
            st.metric(
                "💰 Predicted Revenue",
                f"₹{predicted_revenue:,.2f}",
                border=True
            )

        with kpi2:
            st.metric(
                "💵 Actual Revenue",
                f"₹{revenue:,.2f}",
                border=True
            )

        with kpi3:
            st.metric(
                "Campaign Status",
                business_status,
                border=True
            )

        with kpi4:
            st.metric(
                "🎯 Classifier Confidence",
                f"{confidence:.2f}%",
                border=True
            )

        with kpi5:
            st.metric(
                "💸 Total Acquisition Cost",
                f"₹{total_acquisition_cost:,.2f}",
                border=True
            )

        # -----------------------------
        # Marketing Funnel Performance
        # -----------------------------

        st.divider()
        st.subheader("📈 Marketing Funnel Performance")

        metric_col1, metric_col2, metric_col3 = st.columns(3)

        with metric_col1:
            st.metric(
                "CTR",
                f"{ctr:.2f}%",
                border=True
            )

        with metric_col2:
            st.metric(
                "Lead Rate",
                f"{lead_rate:.2f}%",
                border=True
            )

        with metric_col3:
            st.metric(
                "Conversion Rate",
                f"{conversion_rate:.2f}%",
                border=True
            )

        # -----------------------------
        # Business Interpretation
        # -----------------------------

        st.divider()
        st.subheader("💡 Business Interpretation")

        # Business status based on calculated ROI
        if calculated_roi > 0:
            st.success(
                "The campaign is profitable based on the actual revenue "
                "and total acquisition cost."
            )
        else:
            st.warning(
                "The campaign is making a loss based on the actual revenue "
                "and total acquisition cost. Consider reducing acquisition "
                "cost or improving revenue before scaling the campaign."
            )

        # Compare predicted revenue with total acquisition cost
        if predicted_revenue > total_acquisition_cost:
            st.info(
                "💰 Predicted revenue is higher than the estimated "
                "total acquisition cost."
            )
        else:
            st.info(
                "💸 Estimated total acquisition cost is higher than "
                "predicted revenue. Cost optimisation may be required."
            )

        # Conversion performance
        if conversion_rate >= 50:
            st.info(
                "📈 The lead-to-conversion rate is strong for the "
                "current campaign inputs."
            )
        else:
            st.info(
                "📉 There may be an opportunity to improve the "
                "lead-to-conversion rate."
            )

# -----------------------------
# About the Models
# -----------------------------

st.divider()

with st.expander("🤖 About the Machine Learning Models"):

    st.markdown("### Revenue Prediction Model")

    st.write("**Model:** Random Forest Regressor")
    st.write("**Test R²:** 99.32%")
    st.write("**MAE:** ₹8,550.98")
    st.write("**RMSE:** ₹39,977.12")

    st.info(
        "The Revenue prediction model is ROI-assisted, "
        "so Expected ROI is required as an input."
    )

    st.markdown("### Profit/Loss Classification Model")

    st.write("**Model:** Random Forest Classifier")
    st.write("**Accuracy:** 97.98%")
    st.write("**Precision:** 99.63%")
    st.write("**Recall:** 97.72%")
    st.write("**F1 Score:** 98.66%")

    st.info(
        "The Profit/Loss model is outcome-aware because "
        "Actual Revenue is used as an input while ROI is excluded."
    )

# -----------------------------
# End-to-End ML Pipeline
# -----------------------------

with st.expander("🔄 End-to-End Machine Learning Pipeline"):

    st.markdown(
        """
### Project Workflow

**1. Data Collection**  
Nykaa, Purplle and Tira marketing campaign datasets

⬇️

**2. Data Cleaning**  
Missing values, duplicate checks, Campaign IDs and date conversion

⬇️

**3. Financial Data Correction**  
Revenue, Conversions, Acquisition Cost and ROI relationships validated

⬇️

**4. Feature Engineering**  
CTR, Lead Rate, Conversion Rate, channel features and other interaction features

⬇️

**5. Exploratory Data Analysis**  
Brand, campaign-type, channel, revenue, ROI and profitability analysis

⬇️

**6. Machine Learning**  
Revenue Regression and Profit/Loss Classification

⬇️

**7. Model Evaluation**  
Regression: R², MAE and RMSE  
Classification: Accuracy, Precision, Recall and F1 Score

⬇️

**8. Model Saving**  
Final trained models and feature lists saved using Joblib

⬇️

**9. Streamlit Application**  
New campaign inputs are automatically validated, engineered and encoded

⬇️

**10. Business Output**  
Revenue prediction, Profit/Loss classification, KPIs and business interpretation
"""
    )            

 

