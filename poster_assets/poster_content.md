# KisaanMadad Poster Content

This document outlines the content mapped exactly to the poster skeleton requirements, specifically updated to target agricultural policymakers and macro-planners. You can pass this to your agent to populate the poster layout.

## 1. Header
- **Logo**: [Insert FAST-NUCES University Logo]
- **Department Name**: Department of Computer Science, FAST-NUCES, Lahore

## 2. Title Block
- **Project Title**: KisaanMadad: An Integrated Decision-Support System for Agricultural Policymakers in Punjab, Pakistan
- **Group Members**: Zoraiz Anwar (22L-6998), Ali Anzal (22L-6994), Naail Rayaan (22L-6755)
- **Supervisor**: Dr. Tahir Ejaz

## 3. Introduction (Problem Statement)
- Agriculture contributes **23.54%** to Pakistan's GDP, but operates under extreme structural stress with yield gaps of **40–60%**.
- Policymakers and macro-planners grapple with severe market information asymmetry and extreme crop price volatility.
- Pakistan faces critical water scarcity (per capita availability at **908 m³**), lacking data-driven tools for macro-level water resource allocation.
- Existing digital tools are fragmented, providing isolated functions, and lack the comprehensive English-language interfaces and financial modules required for high-level macroeconomic planning.

## 4. Objectives (Project Goals)
- **Integrated DSS**: Develop an English-language decision-support platform tailored for policymakers and administrators in Punjab.
- **Market Intelligence**: Provide probabilistic crop price forecasts to reduce market distortions and information asymmetry.
- **Strategic Crop Planning**: Recommend macro-level crop planting strategies using multi-criteria scoring (weather, soil, suitability).
- **Resource Allocation**: Optimize regional water management using precise FAO-56 standard irrigation scheduling.
- **Economic Analysis**: Equip planners with macro-level financial models for revenue projections, loan analysis, and systemic cost estimation.

## 5. Methodology (Approach)
- **Price Forecasting**: Utilized probabilistic ML models (CNN-LSTM, Prophet, ARIMA) trained on PAMRA & AMIS daily wholesale mandi prices (2018–2023).
- **Crop Recommendation**: Implemented a multi-criteria scoring algorithm integrating real-time regional weather data (NASA POWER API) and FAO crop calendars.
- **Irrigation Planning**: Calculated reference evapotranspiration ($ET_0$) and crop water needs ($ET_c = K_c \times ET_0$) using the FAO-56 Penman-Monteith approach.
- **Macro Financial Planning**: Developed rule-based macro calculators parameterised from planner inputs and crop income models.
- **Delivery**: An English-language analytical dashboard optimised for highly literate policy stakeholders.

## 6. System Architecture (Diagram)
- *See the provided `architecture_diagram.mermaid` file for the flowchart. The agent can render this using Mermaid.js or you can convert it to an image.*

## 7. Key Features (Screenshots / Photos)
*Note to Agent: Leave placeholders or insert screenshots for the following UI views:*
1. English-language Policymaker Analytical Dashboard
2. Macro Price Forecasting & Volatility Chart
3. Regional Crop Suitability & Recommendation Matrix
4. Regional Irrigation Allocation Schedule (FAO-56)
5. Macro Financial Projections & Systemic Cost Estimations

## 8. Results (Chart or Graph)
*Note to Agent: Use the generated PNG charts (`chart_forecast_accuracy.png` and `chart_water_savings.png`).*

**1. Forecast Accuracy (RMSE in PKR)**
- **Result**: The CNN-LSTM hybrid model demonstrated a **55% reduction in Root Mean Square Error (RMSE)** compared to the traditional ARIMA baseline for 30-day ahead mandi price forecasts (RMSE 110 vs 245).
- **Impact**: Provides policymakers with highly reliable price stability projections to mitigate market shocks.

**2. Regional Water Savings**
- **Result**: The FAO-56 Penman-Monteith irrigation planning module projects a **38% reduction in volumetric water usage** compared to traditional flood irrigation (100% baseline usage drops to 62%).
- **Impact**: Radically increases regional water productivity in a country facing severe per-capita water scarcity.

## 9. Conclusion (Future Work)
**Conclusion:**
- Successfully delivered an integrated, data-driven Decision-Support System that empowers policymakers to reduce market distortions.
- Addressed a major gap by providing FAO-56 compliant $ET_0$ computation and macro financial tools on a mobile platform for administrators.

**Future Work:**
- Expand commodity coverage and scale to additional provinces beyond Punjab.
- Integrate IoT soil moisture sensors and computer vision for real-time, ground-truth agricultural monitoring.
- Implement direct micro-loan integrations for broader economic impact.

## 10. Tools Used (Tech Stack Icons)
*Note to Agent: Use recognizable logos/icons for these technologies:*
- Python / TensorFlow / PyTorch (for CNN-LSTM models)
- NASA POWER API (for Meteorological Data)
- Mobile App Framework (Android SDK / React Native)
- Figma (for UI/UX design)

## 11. Contact
- **Emails**: `l226998@lhr.nu.edu.pk`, `l226994@lhr.nu.edu.pk`, `l226755@lhr.nu.edu.pk`
- **Supervisor**: `tahir.ejaz@nu.edu.pk`
- **QR Code**: *[Placeholder for QR code linking to Project GitHub or Demo Video]*
