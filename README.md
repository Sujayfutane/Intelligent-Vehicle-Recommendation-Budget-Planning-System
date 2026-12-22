# 🚗 DRIVEWISE AI – Intelligent Vehicle Recommendation & Budget Planning System

### AI-Powered Vehicle Discovery, Personalised Recommendations, Budget Planning & Financial Intelligence

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458)
![Scikit Learn](https://img.shields.io/badge/Scikit--Learn-Machine%20Learning-orange)
![Plotly](https://img.shields.io/badge/Plotly-Visualization-3F4F75)
![Status](https://img.shields.io/badge/Project-Development-orange)
![License](https://img.shields.io/badge/License-MIT-green)

---

# 📌 1. Project Overview

**DRIVEWISE AI – Intelligent Vehicle Recommendation & Budget Planning System** is an AI-assisted vehicle discovery and financial planning platform designed to help customers select suitable cars and bikes according to their financial capacity, preferences, and transportation requirements.

Purchasing a vehicle is an important financial decision. Customers frequently struggle to identify vehicles that match their budget while considering fuel type, transmission, vehicle category, features, and ownership expenses.

DRIVEWISE AI addresses these challenges through an interactive Streamlit dashboard that combines vehicle recommendations, budget analysis, intelligent filtering, vehicle comparisons, EMI calculations, and analytical visualisations.

The platform focuses on the Indian automobile market and uses vehicle information with prices represented in Indian Rupees (INR).

The system incorporates a modular AI-agent architecture that processes customer requirements and provides personalised vehicle recommendations.

### Main Capabilities

- AI-powered vehicle recommendations.
- Intelligent budget analysis.
- Car and bike discovery.
- Vehicle comparison.
- Electric vehicle exploration.
- EMI and loan calculations.
- Ownership cost analysis.
- Vehicle analytics.
- Personalised top vehicle selections.
- Recommendation history.

---

# 🎯 2. Project Objectives

The primary objectives are:

1. Develop an intelligent vehicle recommendation platform.
2. Help customers identify vehicles within their financial budget.
3. Implement an AI agent to understand customer requirements.
4. Recommend cars and bikes based on user preferences.
5. Analyse vehicle affordability.
6. Provide vehicle comparison functionality.
7. Calculate estimated monthly EMI.
8. Explore electric vehicles and their characteristics.
9. Provide vehicle market analytics.
10. Visualise vehicle pricing and other important attributes.
11. Develop an interactive Streamlit dashboard.
12. Create a modular and extensible AI-based vehicle decision-support system.

---

# 🚨 3. Problem Statement

Selecting an appropriate vehicle involves evaluating several factors.

Customers need to consider:

- Vehicle purchase price.
- Available budget.
- Fuel type.
- Transmission type.
- Vehicle category.
- Mileage.
- Vehicle features.
- Loan amount.
- Interest rate.
- Monthly EMI.
- Ownership expenses.

Traditional vehicle discovery platforms generally focus on displaying vehicle specifications and prices.

However, customers also need assistance in understanding which vehicles are financially suitable for their individual requirements.

DRIVEWISE AI addresses this problem by integrating vehicle discovery, intelligent recommendations, affordability analysis, comparison, and financial calculations into one application.

---

# 💡 4. Key Features

## 4.1 AI Vehicle Recommendation

The AI recommendation system analyses customer requirements and identifies suitable vehicles.

Recommendation parameters include:

- Available budget.
- Vehicle type.
- Fuel preference.
- Transmission preference.
- Customer requirements.
- Vehicle specifications.

The system ranks suitable vehicles and provides recommendation explanations.

## 4.2 Intelligent Budget Planning

The Budget Analyzer evaluates vehicle affordability.

It helps customers understand:

- Available vehicle options.
- Vehicles within the specified budget.
- Estimated purchase affordability.
- Budget suitability.
- Potential financial requirements.

## 4.3 AI Agent-Based Vehicle Discovery

The AI Agent processes customer queries and extracts relevant requirements.

Examples of requirements include:

- Budget.
- Vehicle category.
- Fuel preference.
- Transmission.
- Other vehicle preferences.

The agent uses these extracted requirements to support personalised vehicle recommendations.

## 4.4 Explore Cars

Customers can explore available cars using vehicle information and filtering criteria.

The car discovery functionality supports:

- Vehicle name.
- Brand.
- Price.
- Fuel type.
- Transmission.
- Mileage.
- Other available specifications.

## 4.5 Explore Bikes

Customers can explore bikes according to their requirements.

The functionality supports:

- Bike discovery.
- Budget filtering.
- Price comparison.
- Vehicle specifications.
- Personalised selection.

## 4.6 Vehicle Comparison

The vehicle comparison module allows customers to evaluate multiple vehicles.

Comparison parameters include:

- Vehicle price.
- Fuel type.
- Mileage.
- Transmission.
- Other available specifications.

The objective is to help customers identify the most appropriate vehicle based on their requirements.

## 4.7 Electric Vehicle Exploration

The EV section provides an interface for exploring electric vehicles.

Customers can examine available EV options and their associated vehicle information.

## 4.8 EMI Calculator

The financial planning functionality calculates estimated monthly loan instalments.

The EMI calculation uses:

- Vehicle purchase price.
- Down payment.
- Loan principal.
- Annual interest rate.
- Loan duration.

The standard EMI formula is:

EMI = P × R × (1 + R)^N / ((1 + R)^N − 1)

Where:

- P = Principal loan amount.
- R = Monthly interest rate.
- N = Total number of monthly instalments.

The calculator helps customers understand the estimated monthly financial commitment.

## 4.9 Vehicle Analytics

The analytics module provides interactive visualisations.

Potential analytical dimensions include:

- Vehicle price distribution.
- Brand comparison.
- Fuel type distribution.
- Car versus bike analysis.
- Vehicle category distribution.
- Price-related comparisons.

Plotly is used to create interactive charts.

## 4.10 Top Vehicle Picks

The system provides a dedicated section for displaying highly suitable vehicle options.

Recommendations are based on available vehicle information and the implemented recommendation logic.

## 4.11 Recommendation History

The application includes a recommendation history section.

The current implementation maintains history within the application session rather than using permanent database storage.

---

# 🧠 5. AI Agent Architecture

One of the important components of DRIVEWISE AI is its modular AI-agent architecture.

The system separates vehicle discovery and financial analysis into specialised modules.

### AI Agent Responsibilities

The AI Agent processes user requirements and extracts structured information.

For example:

Customer query:

"I need a petrol car under ₹12 lakh with automatic transmission."

The agent identifies:

```text
Vehicle Type: Car
Budget: ₹12,00,000
Fuel Type: Petrol
Transmission: Automatic
```

These requirements are then used by the recommendation engine to identify matching vehicles.

### AI Agent Workflow

```text
CUSTOMER QUERY
      |
      v
AI AGENT
      |
      v
QUERY PROCESSING
      |
      v
REQUIREMENT EXTRACTION
      |
      +------------------+
      |                  |
      v                  v
BUDGET ANALYSIS     PREFERENCE ANALYSIS
      |                  |
      +--------+---------+
               |
               v
      RECOMMENDATION ENGINE
               |
               v
       VEHICLE RANKING
               |
               v
     PERSONALISED RESULTS
               |
               v
      CUSTOMER DASHBOARD
```

### Important Technical Note

The current AI Agent is based on structured input processing and rule-based requirement extraction.

It does not yet use a connected Large Language Model or autonomous agent orchestration framework.

---

# 🏗️ 6. System Architecture

The project follows a modular application architecture.

```text
                 CUSTOMER
                    |
                    v
             STREAMLIT APP
                    |
                    v
             CUSTOMER INPUT
                    |
                    v
                AI AGENT
                    |
          +---------+----------+
          |                    |
          v                    v
    BUDGET ANALYZER      PREFERENCE ANALYSIS
          |                    |
          +---------+----------+
                    |
                    v
          RECOMMENDATION ENGINE
                    |
                    v
             VEHICLE DATA
                    |
          +---------+----------+
          |         |          |
          v         v          v
        CARS      BIKES       EVs
          |         |          |
          +---------+----------+
                    |
                    v
           VEHICLE COMPARISON
                    |
                    v
             EMI CALCULATOR
                    |
                    v
            ANALYTICS ENGINE
                    |
                    v
          STREAMLIT VISUALISATION
```

---

# 🗂️ 7. Project Directory Structure

The project was developed using a modular Python structure.

```text
Intelligent Vehicle Recommendation & Budget Planning System/
│
├── app.py
│
├── create_dataset.py
│
├── requirements.txt
│
├── data/
│   ├── cars.csv
│   ├── bikes.csv
│   └── all_vehicles.csv
│
├── modules/
│   ├── __init__.py
│   ├── data_manager.py
│   ├── ai_agent.py
│   ├── budget_analyzer.py
│   ├── recommendation_engine.py
│   ├── vehicle_comparison.py
│   └── visualization.py
│
├── tests/
│
├── assets/
│
└── README.md
```

### Main Files and Responsibilities

| File | Responsibility |
|---|---|
| `app.py` | Main Streamlit dashboard |
| `create_dataset.py` | Generates vehicle datasets |
| `data_manager.py` | Loads and manages vehicle data |
| `ai_agent.py` | Processes customer requirements |
| `budget_analyzer.py` | Analyses vehicle affordability |
| `recommendation_engine.py` | Generates and ranks recommendations |
| `vehicle_comparison.py` | Compares different vehicles |
| `visualization.py` | Creates analytical charts |
| `requirements.txt` | Python dependencies |

The structure above represents the project architecture. Optional folders such as `assets/` and `tests/` should be included in the repository only when they exist in the actual project.

---

# 📊 8. Dataset Development

The project uses locally generated vehicle datasets.

The initial sample dataset contains 16 illustrative vehicle records.

### Dataset Distribution

| Dataset | Number of Records |
|---|---:|
| Cars | 10 |
| Bikes | 6 |
| Total Vehicles | 16 |

These records were created to demonstrate vehicle discovery, recommendation, filtering, comparison, and analytical functionality.

### 8.1 Cars Dataset

File:

```text
data/cars.csv
```

Contains car-related information.

The dataset supports:

- Car discovery.
- Budget filtering.
- Fuel-based filtering.
- Transmission filtering.
- Vehicle recommendations.
- Price comparisons.

### 8.2 Bikes Dataset

File:

```text
data/bikes.csv
```

Contains bike-related information.

It supports:

- Bike discovery.
- Price filtering.
- Vehicle specifications.
- Bike recommendations.

### 8.3 Combined Vehicle Dataset

File:

```text
data/all_vehicles.csv
```

Contains the combined vehicle information from the car and bike datasets.

This dataset provides a unified source for vehicle analysis and recommendations.

### Dataset Generation

The dataset generation script is:

```text
create_dataset.py
```

Run:

```bash
python create_dataset.py
```

This generates the initial sample vehicle datasets.

**Important:** The initial 16 records are illustrative sample data, not a complete or live Indian automobile market database. Vehicle prices and specifications should be verified against official manufacturer information before making real purchasing decisions.

---

# 🖥️ 9. Streamlit Dashboard – 11 Sections

The project includes an interactive Streamlit dashboard organised into 11 functional sections.

### 1. Overview

Provides a general overview of the vehicle recommendation platform.

Displays key vehicle information and dashboard-level insights.

### 2. AI Agent

Allows customers to enter vehicle requirements.

The agent processes the query and identifies:

- Budget.
- Vehicle type.
- Fuel preference.
- Transmission preference.
- Other supported requirements.

### 3. Budget Recommendations

Provides vehicle suggestions based on the customer's financial budget.

### 4. Explore Cars

Allows users to browse and filter available cars.

### 5. Explore Bikes

Allows users to browse and filter available bikes.

### 6. Vehicle Comparison

Provides a comparison interface for evaluating selected vehicles.

### 7. Electric Vehicles

Provides an interface for exploring electric vehicle options.

### 8. EMI Calculator

Calculates estimated monthly loan instalments.

### 9. Analytics

Displays vehicle-related analytical information through interactive visualisations.

### 10. Top Picks

Displays selected vehicle recommendations based on the implemented ranking logic.

### 11. Recommendation History

Displays previously generated recommendations within the current application session.

---

# ⚙️ 10. Recommendation Engine

The recommendation engine evaluates vehicles against customer requirements.

The process includes:

1. Receiving customer preferences.
2. Identifying relevant vehicle attributes.
3. Filtering unsuitable vehicles.
4. Evaluating matching vehicles.
5. Calculating suitability scores.
6. Ranking available recommendations.
7. Displaying the results.

### Recommendation Parameters

| Parameter | Purpose |
|---|---|
| Budget | Evaluates affordability |
| Vehicle Type | Identifies car or bike |
| Fuel Type | Matches fuel preference |
| Transmission | Matches transmission requirements |
| Specifications | Supports vehicle suitability |
| Customer Preferences | Improves recommendation relevance |

The current implementation uses structured filtering and weighted ranking logic rather than a trained recommendation model.

---

# 💰 11. Budget Analysis and Financial Planning

The Budget Analyzer helps customers understand the financial suitability of different vehicles.

### Main Functions

- Budget-based vehicle filtering.
- Price evaluation.
- Affordable vehicle identification.
- Vehicle suitability analysis.
- Financial planning support.

### EMI Calculation

The EMI calculator estimates monthly loan instalments based on loan principal, interest rate, and duration.

### Ownership Cost Analysis

The project architecture also includes ownership-cost analysis as part of the broader vehicle affordability concept.

A comprehensive real-world ownership estimate can include:

- Purchase price.
- Insurance.
- Fuel or electricity.
- Maintenance.
- Servicing.
- Registration.
- Other applicable expenses.

Actual ownership costs require verified vehicle-specific and location-specific information.

---

# 📈 12. Data Visualisation

The project uses Plotly for interactive visualisation.

The visualisation module is:

```text
modules/visualization.py
```

The analytics functionality supports the presentation of vehicle-related information through charts.

Potential chart categories include:

- Vehicle price comparisons.
- Brand distribution.
- Fuel type analysis.
- Vehicle category analysis.
- Car and bike comparisons.
- Budget-related vehicle distribution.

Interactive visualisations make it easier for customers to understand vehicle characteristics and pricing.

---

# 🛠️ 13. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.13 | Main programming language |
| Streamlit | Interactive dashboard |
| Pandas | Data processing |
| NumPy | Numerical computations |
| Scikit-learn | Machine learning toolkit and future model development |
| Plotly | Interactive charts |
| CSV | Dataset storage |
| Custom CSS | Dashboard styling |
| Visual Studio Code | Development environment |

### Development Environment

- Operating System: Windows.
- IDE: Visual Studio Code.
- Terminal: PowerShell.
- Python Version: 3.13.
- Application Framework: Streamlit.

---

# 📦 14. Installation and Setup

Follow these steps to run DRIVEWISE AI locally.

### Step 1: Clone Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to Project Folder

```powershell
cd "Intelligent Vehicle Recommendation & Budget Planning System"
```

### Step 3: Create Virtual Environment

```powershell
python -m venv .venv
```

### Step 4: Activate Virtual Environment

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Upgrade pip

```bash
python -m pip install --upgrade pip
```

### Step 6: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 7: Generate Vehicle Datasets

```bash
python create_dataset.py
```

### Step 8: Run Streamlit Application

```bash
python -m streamlit run app.py
```

### Step 9: Open Dashboard

The application will normally be available at:

```text
http://localhost:8501
```

---

# 📋 15. Requirements File

The project's `requirements.txt` should include:

```text
streamlit
pandas
numpy
plotly
scikit-learn
```

Install dependencies using:

```bash
python -m pip install -r requirements.txt
```

---

# 🔧 16. Development and Debugging

During development, several application integration issues were identified and addressed.

### Issue 1: Module Import Error

Error:

```text
ModuleNotFoundError: No module named 'modules'
```

Cause:

A Python module was executed directly from inside the `modules` directory, resulting in an incorrect import context.

Resolution:

Run the application from the project root directory.

For testing individual modules, use module execution:

```bash
python -m modules.vehicle_comparison
```

### Issue 2: Streamlit Column Assignment Error

Error:

```text
ValueError: too many values to unpack (expected 2)
```

Cause:

The number of variables assigned did not match the number of columns returned by `st.columns()`.

Resolution:

The column assignments were reviewed and corrected to match the number of generated columns.

### Issue 3: Dashboard Header and Footer Rendering

During dashboard development, HTML and CSS rendering issues caused parts of the header and footer to appear as raw code.

The application code was reviewed to improve the rendering of HTML and CSS within Streamlit.

Special attention was given to:

- Header rendering.
- Footer rendering.
- Page layout consistency.
- HTML rendering.
- Dashboard styling.
- Page-level integration.

### Issue 4: Main Application Integration

The main `app.py` file was reviewed to align the different functional modules.

The objective was to maintain consistency between:

- AI Agent.
- Budget Analyzer.
- Recommendation Engine.
- Vehicle Comparison.
- Data Manager.
- Visualisation Module.

These debugging activities helped establish a more consistent dashboard and modular application structure.

---

# 📊 17. Current Project Development Status

| Component | Status |
|---|---|
| Project architecture | Developed |
| Project title and structure | Established |
| Vehicle dataset generation | Implemented |
| Cars dataset | Generated |
| Bikes dataset | Generated |
| Combined vehicle dataset | Generated |
| Data management module | Implemented |
| AI Agent | Implemented |
| Budget Analyzer | Implemented |
| Recommendation Engine | Implemented |
| Vehicle Comparison | Implemented |
| Visualisation Module | Implemented |
| Streamlit dashboard | Developed |
| Overview page | Developed |
| AI Agent page | Developed |
| Budget recommendations | Developed |
| Explore Cars | Developed |
| Explore Bikes | Developed |
| Vehicle Comparison page | Developed |
| Electric Vehicle section | Developed |
| EMI Calculator | Developed |
| Analytics page | Developed |
| Top Picks | Developed |
| Recommendation History | Developed |
| Dashboard header and footer integration | Updated |
| Persistent recommendation history | Planned |
| SQLite database integration | Planned |
| Live vehicle data integration | Planned |
| LLM-based AI agent | Planned |
| Advanced ML recommendation model | Planned |

---

# 🔮 18. Future Enhancements

The project can be extended with additional intelligent features.

## 18.1 Live Vehicle Database Integration

Integrate verified vehicle specifications and pricing information from reliable automobile data sources.

## 18.2 Advanced AI Agent

Integrate Large Language Models to enable natural-language vehicle discovery.

Example:

"I want a family car with good mileage, automatic transmission, and a budget of ₹15 lakh."

The system could process the query and generate more flexible recommendations.

## 18.3 Advanced Machine Learning

Introduce trained recommendation models.

Potential approaches:

- Content-based filtering.
- Collaborative filtering.
- Hybrid recommendation systems.
- Classification models.
- Vehicle suitability prediction.

## 18.4 SQLite Database

Introduce persistent storage for:

- Customer profiles.
- Vehicle information.
- Search history.
- Recommendation history.
- Saved vehicles.
- Financial calculations.

## 18.5 Advanced Ownership Cost Prediction

Develop a more comprehensive ownership-cost calculator.

## 18.6 Vehicle Resale Value Prediction

Predict estimated resale values using vehicle characteristics and historical market information.

## 18.7 Customer Authentication

Introduce customer login, registration, and saved vehicle preferences.

## 18.8 Vehicle Financing Assistance

Extend financial planning with:

- Loan eligibility estimation.
- Down-payment analysis.
- Interest comparison.
- Loan tenure comparison.

## 18.9 Voice-Based Vehicle Search

Allow customers to describe their vehicle requirements through voice input.

## 18.10 Advanced Analytics

Introduce additional analytics for vehicle brands, market segments, pricing trends, and customer preferences.

---

# 🔐 19. Data Quality and Reliability

Vehicle recommendations depend on the quality and accuracy of the underlying dataset.

Future production improvements should include:

- Verified manufacturer specifications.
- Updated vehicle pricing.
- Consistent measurement units.
- Missing-value handling.
- Duplicate-record removal.
- Data validation.
- Reliable mileage information.
- Accurate fuel and transmission classification.

The initial dataset is intended for demonstration and development purposes.

Recommendations and EMI outputs should be treated as estimates rather than guaranteed purchasing or financing offers.

---

# 🎓 20. Academic and Research Scope

DRIVEWISE AI demonstrates the practical application of Artificial Intelligence, recommendation systems, data analytics, and financial decision-support systems in the automobile industry.

The project combines:

- Artificial Intelligence.
- Machine Learning.
- Recommendation Systems.
- Data Science.
- Financial Analytics.
- Decision Support Systems.
- Human-Computer Interaction.
- Interactive Data Visualisation.

It provides a foundation for further research into intelligent vehicle selection, customer preference modelling, and personalised automobile recommendation systems.

---

# 👨‍💻 21. Project Information

**Project Name:**

DRIVEWISE AI

**Full Project Title:**

Intelligent Vehicle Recommendation & Budget Planning System

**Project Domain:**

Artificial Intelligence / Machine Learning / Data Analytics / Automobile Technology

**Programming Language:**

Python

**Frontend Framework:**

Streamlit

**Data Processing:**

Pandas and NumPy

**Machine Learning Toolkit:**

Scikit-learn

**Visualisation:**

Plotly

**Dataset Format:**

CSV

**Development Environment:**

Visual Studio Code

**Target Market:**

Indian Automobile Market

**Currency:**

Indian Rupee (INR)

**Development Date:**

21 December 2026

---

# 📜 22. License

This project is intended for educational, academic, and research purposes.

The repository may be distributed under the MIT License if the author chooses that licensing arrangement.

---

# ⭐ 23. Key Project Highlights

- AI-powered vehicle discovery.
- Personalised car and bike recommendations.
- Intelligent budget analysis.
- Rule-based AI Agent.
- Weighted vehicle ranking.
- Vehicle comparison.
- Electric vehicle exploration.
- EMI calculation.
- Ownership-cost planning.
- Interactive Plotly analytics.
- 11 dashboard sections.
- Modular Python architecture.
- Locally generated vehicle datasets.
- Streamlit-based user interface.

---

# 🚗 Conclusion

**DRIVEWISE AI – Intelligent Vehicle Recommendation & Budget Planning System** aims to simplify the vehicle selection and purchasing decision-making process through Artificial Intelligence and data-driven analysis.

By combining vehicle discovery, personalised recommendations, affordability analysis, vehicle comparison, and financial planning, the platform provides customers with an integrated automobile decision-support experience.

The modular architecture also provides opportunities for future integration of advanced machine learning, LLM-based agents, persistent databases, and live automobile market information.

### DRIVEWISE AI – Making Smarter Vehicle Decisions Through Artificial Intelligence.
