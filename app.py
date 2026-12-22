import os
import re
import html
import sys
from datetime import datetime

import streamlit as st
import pandas as pd
import numpy as np

try:
    import plotly.express as px
    import plotly.graph_objects as go
except ImportError:
    px = None
    go = None


# ==========================================================
# 1. PROJECT CONFIGURATION
# ==========================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATASET_DIR = os.path.join(BASE_DIR, "dataset")

if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

st.set_page_config(
    page_title="DRIVEWISE AI | Smart Vehicle Advisor",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================================
# 2. GLOBAL CSS
# ==========================================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #101827, #111F32, #15283A);
    color: #F8FAFC;
}

[data-testid="stSidebar"] {
    background: #0B1422;
    border-right: 1px solid #25364B;
}

[data-testid="stSidebar"] * {
    color: #E2E8F0;
}

.main .block-container {
    padding-top: 1.8rem;
    padding-bottom: 2rem;
    max-width: 1450px;
}

.drivewise-header {
    background: linear-gradient(120deg, #0F2742, #164E63, #0F2742);
    padding: 32px;
    border-radius: 20px;
    border: 1px solid #28718A;
    margin-bottom: 25px;
    text-align: center;
    box-shadow: 0 8px 25px rgba(0,0,0,0.18);
}

.drivewise-header h1 {
    color: white;
    font-size: 37px;
    font-weight: 800;
    margin: 0;
    letter-spacing: -1px;
}

.drivewise-header p {
    color: #BAE6FD;
    font-size: 14px;
    margin-top: 10px;
    margin-bottom: 0;
}

.section-title {
    font-size: 23px;
    font-weight: 750;
    color: #F8FAFC;
    margin-top: 25px;
    margin-bottom: 15px;
}

.metric-card {
    background: linear-gradient(145deg, #1D3048, #152438);
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #344B66;
    min-height: 120px;
    margin-bottom: 12px;
}

.metric-label {
    font-size: 12px;
    color: #A8B8CA;
    font-weight: 700;
    letter-spacing: 1px;
}

.metric-value {
    font-size: 27px;
    font-weight: 800;
    color: white;
    margin-top: 12px;
}

.vehicle-card {
    background: linear-gradient(145deg, #1D3048, #152438);
    padding: 21px;
    border-radius: 16px;
    border: 1px solid #354B65;
    margin-bottom: 15px;
    box-shadow: 0 5px 15px rgba(0,0,0,0.12);
}

.vehicle-name {
    font-size: 21px;
    font-weight: 750;
    color: white;
}

.vehicle-brand {
    font-size: 12px;
    color: #9DB2C8;
    margin-bottom: 7px;
}

.vehicle-price {
    font-size: 23px;
    font-weight: 800;
    color: #34D399;
    margin-top: 12px;
}

.vehicle-details {
    color: #CBD5E1;
    font-size: 13px;
    line-height: 1.9;
}

.ai-box {
    background: linear-gradient(135deg, #1D3652, #15283E);
    border: 1px solid #426080;
    border-radius: 16px;
    padding: 22px;
    margin-bottom: 20px;
}

.drivewise-footer {
    background: #0B1422;
    border: 1px solid #25364B;
    border-radius: 16px;
    padding: 27px;
    margin-top: 45px;
    text-align: center;
}

.drivewise-footer h3 {
    color: #38BDF8;
    font-size: 22px;
    margin-bottom: 8px;
}

.drivewise-footer p {
    color: #94A3B8;
    font-size: 12px;
    margin: 5px;
}

.stButton > button {
    background: linear-gradient(90deg, #0EA5E9, #2563EB);
    color: white;
    border: none;
    border-radius: 9px;
    font-weight: 650;
    padding: 9px 18px;
}

.stButton > button:hover {
    background: #0284C7;
    color: white;
    border: none;
}

div[data-testid="stMetric"] {
    background: #1A2A40;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #354B65;
}

.stTextInput input,
.stNumberInput input {
    border-radius: 8px;
}

hr {
    border-color: #354B65;
}

</style>
""", unsafe_allow_html=True)


# ==========================================================
# 3. GENERAL UTILITIES
# ==========================================================

def format_price(value):
    try:
        if pd.isna(value):
            return "N/A"
        return f"₹{float(value):,.0f}"
    except (ValueError, TypeError):
        return "N/A"


def safe_text(value):
    if pd.isna(value):
        return "N/A"
    return html.escape(str(value))


def display_header(title, subtitle):
    st.markdown(
        f"""
        <div class="drivewise-header">
            <h1>{html.escape(title)}</h1>
            <p>{html.escape(subtitle)}</p>
        </div>
        """,
        unsafe_allow_html=True
    )


def display_footer():
    st.markdown("""
    <div class="drivewise-footer">
        <h3>🚗 DRIVEWISE AI</h3>
        <p>Intelligent Vehicle Recommendation & Budget Planning System</p>
        <p>Smart mobility. Smarter decisions.</p>
        <p>Vehicle discovery | Budget planning | AI-assisted recommendations</p>
        <p>© 2026 DRIVEWISE AI | Educational Project</p>
    </div>
    """, unsafe_allow_html=True)


def metric_card(label, value):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{html.escape(str(label))}</div>
            <div class="metric-value">{html.escape(str(value))}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def show_dataframe(data):
    if isinstance(data, pd.DataFrame) and not data.empty:
        st.dataframe(
            data,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("No records available.")


def safe_number(value, default=0):
    try:
        number = float(value)
        return number if np.isfinite(number) else default
    except (ValueError, TypeError):
        return default


def normalize_text(value):
    return str(value).strip().lower()


# ==========================================================
# 4. DATASET LOADING
# ==========================================================

def find_dataset():
    """
    First tries the existing project data_manager.
    If unavailable, searches the dataset folder for CSV files.
    """

    try:
        from modules.data_manager import get_project_data

        result = get_project_data()

        if isinstance(result, pd.DataFrame) and not result.empty:
            return result.copy()

    except Exception:
        pass

    possible_files = [
        os.path.join(DATASET_DIR, "all_vehicles.csv"),
        os.path.join(DATASET_DIR, "cars.csv"),
        os.path.join(DATASET_DIR, "bikes.csv")
    ]

    frames = []

    for path in possible_files:
        if os.path.exists(path):
            try:
                temp = pd.read_csv(path)
                if not temp.empty:
                    frames.append(temp)
            except Exception:
                continue

    if frames:
        return pd.concat(frames, ignore_index=True)

    if os.path.isdir(DATASET_DIR):
        for filename in os.listdir(DATASET_DIR):
            if filename.lower().endswith(".csv"):
                path = os.path.join(DATASET_DIR, filename)

                try:
                    temp = pd.read_csv(path)
                    if not temp.empty:
                        frames.append(temp)
                except Exception:
                    continue

    if frames:
        return pd.concat(frames, ignore_index=True)

    raise FileNotFoundError(
        "No vehicle dataset was found in the dataset folder."
    )


@st.cache_data
def load_vehicle_data():
    data = find_dataset()

    data.columns = [
        str(column).strip().lower().replace(" ", "_")
        for column in data.columns
    ]

    aliases = {
        "vehicle_name": "model",
        "name": "model",
        "manufacturer": "brand",
        "company": "brand",
        "type": "vehicle_type",
        "category": "vehicle_type",
        "price_inr": "price",
        "ex_showroom_price": "price",
        "fuel": "fuel_type",
        "mileage_kmpl": "mileage",
        "range_km": "mileage",
        "gearbox": "transmission"
    }

    data = data.rename(
        columns={
            old: new
            for old, new in aliases.items()
            if old in data.columns and new not in data.columns
        }
    )

    required = [
        "brand",
        "model",
        "vehicle_type",
        "price"
    ]

    missing = [
        column for column in required
        if column not in data.columns
    ]

    if missing:
        raise ValueError(
            "Dataset is missing required columns: "
            + ", ".join(missing)
        )

    defaults = {
        "fuel_type": "Unknown",
        "transmission": "Unknown",
        "mileage": 0,
        "safety_rating": 0,
        "popularity_score": 50,
        "maintenance_cost": 0
    }

    for column, default in defaults.items():
        if column not in data.columns:
            data[column] = default

    data["price"] = pd.to_numeric(
        data["price"], errors="coerce"
    )

    for column in [
        "mileage",
        "safety_rating",
        "popularity_score",
        "maintenance_cost"
    ]:
        data[column] = pd.to_numeric(
            data[column], errors="coerce"
        )

    data = data.dropna(
        subset=["brand", "model", "vehicle_type", "price"]
    ).copy()

    data["brand"] = data["brand"].astype(str).str.strip()
    data["model"] = data["model"].astype(str).str.strip()
    data["vehicle_type"] = (
        data["vehicle_type"].astype(str).str.strip().str.title()
    )
    data["fuel_type"] = (
        data["fuel_type"].astype(str).str.strip().str.title()
    )
    data["transmission"] = (
        data["transmission"].astype(str).str.strip().str.title()
    )

    data = data[data["price"] > 0].copy()

    if data.empty:
        raise ValueError("No valid vehicle records are available.")

    if "vehicle_id" not in data.columns:
        data["vehicle_id"] = [
            f"VEH{index + 1:04d}"
            for index in range(len(data))
        ]

    data["vehicle_id"] = data["vehicle_id"].astype(str)

    data = data.drop_duplicates(
        subset=["brand", "model", "vehicle_type", "price"]
    ).reset_index(drop=True)

    return data


try:
    df = load_vehicle_data()

except Exception as error:
    st.error("Unable to load the vehicle dataset.")
    st.warning(str(error))
    st.info(
        "Check your dataset folder and ensure that your CSV files "
        "contain brand, model, vehicle_type and price columns."
    )
    st.stop()


# ==========================================================
# 5. VEHICLE STATISTICS
# ==========================================================

def get_statistics(data):
    return {
        "total_vehicles": len(data),
        "total_cars": int(
            data["vehicle_type"].str.lower().eq("car").sum()
        ),
        "total_bikes": int(
            data["vehicle_type"].str.lower().eq("bike").sum()
        ),
        "total_brands": int(data["brand"].nunique()),
        "average_price": data["price"].mean()
    }


statistics = get_statistics(df)


# ==========================================================
# 6. VEHICLE CARDS
# ==========================================================

def display_vehicle_cards(vehicles):
    if vehicles is None or vehicles.empty:
        st.warning("No matching vehicles were found.")
        return

    for _, vehicle in vehicles.iterrows():

        brand = safe_text(vehicle.get("brand", "Unknown"))
        model = safe_text(vehicle.get("model", "Unknown"))
        category = safe_text(vehicle.get("vehicle_type", "Unknown"))
        fuel = safe_text(vehicle.get("fuel_type", "Unknown"))
        transmission = safe_text(
            vehicle.get("transmission", "Unknown")
        )
        mileage = safe_text(vehicle.get("mileage", "N/A"))
        safety = safe_text(vehicle.get("safety_rating", "N/A"))
        popularity = safe_text(
            vehicle.get("popularity_score", "N/A")
        )

        price = format_price(vehicle.get("price"))

        st.markdown(
            f"""
            <div class="vehicle-card">
                <div class="vehicle-brand">{brand} | {category}</div>
                <div class="vehicle-name">{model}</div>
                <div class="vehicle-price">{price}</div>
                <hr>
                <div class="vehicle-details">
                    ⛽ Fuel: {fuel}
                    &nbsp;&nbsp; | &nbsp;&nbsp;
                    ⚙️ Transmission: {transmission}
                    <br>
                    🛣️ Mileage / Range: {mileage}
                    &nbsp;&nbsp; | &nbsp;&nbsp;
                    ⭐ Safety: {safety}
                    <br>
                    🏅 Popularity: {popularity}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        if "recommendation_score" in vehicle.index:
            score = safe_number(
                vehicle.get("recommendation_score", 0)
            )
            st.progress(min(max(score / 100, 0), 1))
            st.caption(f"AI Suitability Score: {score:.1f}/100")


# ==========================================================
# 7. RECOMMENDATION ENGINE
# ==========================================================

def calculate_recommendation_score(data):
    result = data.copy()

    if result.empty:
        return result

    price_max = max(
        safe_number(result["price"].max(), 1), 1
    )

    mileage_max = max(
        safe_number(result["mileage"].max(), 1), 1
    )

    popularity = pd.to_numeric(
        result["popularity_score"], errors="coerce"
    ).fillna(50)

    safety = pd.to_numeric(
        result["safety_rating"], errors="coerce"
    ).fillna(0)

    mileage = pd.to_numeric(
        result["mileage"], errors="coerce"
    ).fillna(0)

    price_score = (
        1 - result["price"] / price_max
    ) * 35

    mileage_score = (
        mileage / mileage_max
    ) * 25

    safety_score = (
        safety / max(safe_number(safety.max(), 5), 1)
    ) * 20

    popularity_score = (
        popularity / max(safe_number(popularity.max(), 100), 1)
    ) * 20

    result["recommendation_score"] = (
        price_score
        + mileage_score
        + safety_score
        + popularity_score
    ).clip(0, 100).round(2)

    return result.sort_values(
        "recommendation_score",
        ascending=False
    )


def recommend_vehicles(
    data,
    budget,
    vehicle_type="All",
    fuel_type="All",
    transmission="All",
    top_n=5,
    prioritize_mileage=False,
    prioritize_safety=False
):
    result = data.copy()

    result = result[result["price"] <= budget]

    if vehicle_type != "All":
        result = result[
            result["vehicle_type"].str.lower()
            == vehicle_type.lower()
        ]

    if fuel_type != "All":
        result = result[
            result["fuel_type"].str.lower()
            == fuel_type.lower()
        ]

    if transmission != "All":
        result = result[
            result["transmission"].str.lower()
            == transmission.lower()
        ]

    if result.empty:
        return result

    result = calculate_recommendation_score(result)

    if prioritize_mileage:
        result = result.sort_values(
            ["mileage", "recommendation_score"],
            ascending=[False, False]
        )

    elif prioritize_safety:
        result = result.sort_values(
            ["safety_rating", "recommendation_score"],
            ascending=[False, False]
        )

    return result.head(top_n)


# ==========================================================
# 8. CHART FUNCTIONS
# ==========================================================

def show_chart(chart):
    if chart is not None:
        st.plotly_chart(
            chart,
            use_container_width=True
        )


def price_chart(data):
    if px is None or data.empty:
        return

    chart = px.histogram(
        data,
        x="price",
        color="vehicle_type",
        nbins=20,
        title="Vehicle Price Distribution",
        template="plotly_dark"
    )

    show_chart(chart)


def brand_chart(data):
    if px is None or data.empty:
        return

    counts = (
        data.groupby("brand")
        .size()
        .reset_index(name="vehicle_count")
        .sort_values("vehicle_count", ascending=False)
        .head(15)
    )

    chart = px.bar(
        counts,
        x="brand",
        y="vehicle_count",
        title="Vehicles by Brand",
        template="plotly_dark"
    )

    show_chart(chart)


def fuel_chart(data):
    if px is None or data.empty:
        return

    counts = data["fuel_type"].value_counts().reset_index()
    counts.columns = ["fuel_type", "count"]

    chart = px.pie(
        counts,
        names="fuel_type",
        values="count",
        title="Fuel Type Distribution",
        hole=0.45,
        template="plotly_dark"
    )

    show_chart(chart)


def mileage_chart(data):
    if px is None or data.empty:
        return

    valid = data[data["mileage"] > 0]

    if valid.empty:
        st.info("Mileage information is unavailable.")
        return

    chart = px.bar(
        valid.nlargest(15, "mileage"),
        x="model",
        y="mileage",
        color="brand",
        title="Top Mileage Vehicles",
        template="plotly_dark"
    )

    show_chart(chart)


def safety_chart(data):
    if px is None or data.empty:
        return

    valid = data[data["safety_rating"] > 0]

    if valid.empty:
        st.info("Safety rating information is unavailable.")
        return

    chart = px.bar(
        valid.nlargest(15, "safety_rating"),
        x="model",
        y="safety_rating",
        color="brand",
        title="Vehicle Safety Ratings",
        template="plotly_dark"
    )

    show_chart(chart)


def price_mileage_chart(data):
    if px is None or data.empty:
        return

    valid = data[data["mileage"] > 0]

    if valid.empty:
        st.info("Price and mileage data is unavailable.")
        return

    chart = px.scatter(
        valid,
        x="mileage",
        y="price",
        color="vehicle_type",
        hover_name="model",
        size="popularity_score",
        title="Vehicle Price vs Mileage",
        template="plotly_dark"
    )

    show_chart(chart)


def recommendation_chart(data):
    if px is None or data.empty:
        return

    if "recommendation_score" not in data.columns:
        data = calculate_recommendation_score(data)

    chart = px.bar(
        data,
        x="model",
        y="recommendation_score",
        color="brand",
        title="Vehicle Recommendation Scores",
        template="plotly_dark"
    )

    show_chart(chart)


def comparison_chart(data):
    if px is None or data.empty:
        return

    chart = px.bar(
        data,
        x="model",
        y="price",
        color="brand",
        title="Vehicle Price Comparison",
        template="plotly_dark"
    )

    show_chart(chart)


# ==========================================================
# 9. EMI AND OWNERSHIP CALCULATIONS
# ==========================================================

def calculate_down_payment(price, percentage):
    return price * percentage / 100


def calculate_loan_amount(price, down_payment):
    return max(price - down_payment, 0)


def calculate_emi(principal, annual_rate, years):
    if principal <= 0 or years <= 0:
        return 0

    months = years * 12
    monthly_rate = annual_rate / 12 / 100

    if monthly_rate == 0:
        return principal / months

    factor = (1 + monthly_rate) ** months

    return (
        principal * monthly_rate * factor
        / (factor - 1)
    )


def calculate_ownership_cost(
    price,
    maintenance,
    fuel,
    insurance,
    years
):
    return (
        price
        + (maintenance + fuel + insurance) * years
    )


# ==========================================================
# 10. AI-STYLE QUERY PROCESSING
# ==========================================================

def extract_budget(prompt):
    text = prompt.lower().replace(",", "")

    lakh_match = re.search(
        r"(\d+(?:\.\d+)?)\s*(?:lakh|lac|lakhs|lacs)",
        text
    )

    if lakh_match:
        return float(lakh_match.group(1)) * 100000

    crore_match = re.search(
        r"(\d+(?:\.\d+)?)\s*crore",
        text
    )

    if crore_match:
        return float(crore_match.group(1)) * 10000000

    rupee_match = re.search(
        r"(?:under|below|within|budget|₹|rs\.?)\s*"
        r"(\d+(?:\.\d+)?)",
        text
    )

    if rupee_match:
        value = float(rupee_match.group(1))

        if value < 1000:
            return value * 100000

        return value

    return None


def process_ai_query(prompt, data):
    """
    Rule-based assistant fallback.
    This feature does not claim to be a trained language model.
    """

    text = prompt.lower()

    budget = extract_budget(prompt)

    if any(word in text for word in ["bike", "motorcycle", "scooter"]):
        category = "Bike"
    elif any(word in text for word in ["car", "suv", "sedan", "hatchback"]):
        category = "Car"
    else:
        category = "All"

    fuel = "All"

    for option in ["petrol", "diesel", "electric", "hybrid", "cng"]:
        if option in text:
            fuel = option.title()
            break

    if budget is None:
        budget = safe_number(data["price"].median(), 500000)

    results = recommend_vehicles(
        data=data,
        budget=budget,
        vehicle_type=category,
        fuel_type=fuel,
        top_n=5
    )

    message = (
        f"I analyzed your request with a budget of "
        f"{format_price(budget)}. "
        f"Your selected vehicle category is {category} "
        f"and fuel preference is {fuel}."
    )

    if results.empty:
        message += (
            " I could not find matching vehicles. "
            "Try increasing your budget or changing your filters."
        )
    else:
        message += (
            f" I found {len(results)} matching vehicles "
            "from your project dataset."
        )

    return message, results


# ==========================================================
# 11. SESSION STATE
# ==========================================================

if "chat_messages" not in st.session_state:
    st.session_state.chat_messages = []

if "customer_history" not in st.session_state:
    st.session_state.customer_history = []

if "last_recommendations" not in st.session_state:
    st.session_state.last_recommendations = pd.DataFrame()


# ==========================================================
# 12. SIDEBAR NAVIGATION
# ==========================================================

with st.sidebar:

    st.markdown("""
    <div style="text-align:center;padding:15px 0;">
        <div style="font-size:48px;">🚗</div>
        <div style="font-size:27px;font-weight:800;color:white;">
            DRIVEWISE AI
        </div>
        <div style="font-size:11px;color:#94A3B8;">
            INTELLIGENT VEHICLE ADVISOR
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "🏠 Dashboard Overview",
            "🤖 AI Vehicle Agent",
            "💰 Budget Recommendations",
            "🚘 Explore Cars",
            "🏍️ Explore Bikes",
            "⚖️ Compare Vehicles",
            "🔋 Electric Vehicles",
            "💳 EMI Calculator",
            "📊 Market Analytics",
            "⭐ Top Picks",
            "📋 Customer History"
        ],
        key="main_navigation"
    )

    st.divider()

    st.caption("DRIVEWISE AI | Version 2.0")
    st.caption("Smart mobility. Smarter decisions.")
    st.caption(f"Vehicles in dataset: {len(df)}")


# ==========================================================
# PAGE 1 - DASHBOARD OVERVIEW
# ==========================================================

if page == "🏠 Dashboard Overview":

    display_header(
        "🚗 DRIVEWISE AI",
        "Intelligent Vehicle Recommendation & Budget Planning System"
    )

    st.markdown(
        "### Welcome to your intelligent vehicle discovery platform."
    )

    st.write(
        "Discover, compare and select vehicles according "
        "to your budget and personal requirements."
    )

    st.divider()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        metric_card(
            "TOTAL VEHICLES",
            statistics["total_vehicles"]
        )

    with col2:
        metric_card(
            "AVAILABLE CARS",
            statistics["total_cars"]
        )

    with col3:
        metric_card(
            "AVAILABLE BIKES",
            statistics["total_bikes"]
        )

    with col4:
        metric_card(
            "TOTAL BRANDS",
            statistics["total_brands"]
        )

    st.markdown(
        '<div class="section-title">Vehicle Market Insights</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        price_chart(df)

    with col2:
        fuel_chart(df)

    col1, col2 = st.columns(2)

    with col1:
        brand_chart(df)

    with col2:
        price_mileage_chart(df)

    st.markdown("### Explore Available Vehicles")

    display_vehicle_cards(df.head(5))

    st.markdown("### Vehicle Dataset Preview")

    show_dataframe(
        df[
            [
                "vehicle_id",
                "brand",
                "model",
                "vehicle_type",
                "price",
                "fuel_type",
                "mileage"
            ]
        ].head(10)
    )


# ==========================================================
# PAGE 2 - AI VEHICLE AGENT
# ==========================================================

elif page == "🤖 AI Vehicle Agent":

    display_header(
        "🤖 DriveWise AI Assistant",
        "Your intelligent personal vehicle consultant"
    )

    st.markdown("""
    <div class="ai-box">
        <h3>👋 Hello! I am DriveWise AI.</h3>
        I can help you explore vehicles based on:
        <ul>
            <li>Purchasing budget</li>
            <li>Car or bike requirements</li>
            <li>Fuel preferences</li>
            <li>Mileage requirements</li>
            <li>Safety and maintenance preferences</li>
        </ul>
        <b>Example:</b>
        Suggest a petrol family car under 10 lakh.
    </div>
    """, unsafe_allow_html=True)

    suggestions = [
        "Suggest a family car under 10 lakh",
        "Best petrol bike under 2 lakh",
        "Suggest an electric vehicle under 10 lakh",
        "Find a car under 15 lakh"
    ]

    cols = st.columns(2)

    for index, suggestion in enumerate(suggestions):
        with cols[index % 2]:
            if st.button(
                suggestion,
                key=f"ai_suggestion_{index}",
                use_container_width=True
            ):
                st.session_state.pending_query = suggestion

    for message in st.session_state.chat_messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

            if (
                message["role"] == "assistant"
                and isinstance(message.get("vehicles"), pd.DataFrame)
            ):
                display_vehicle_cards(message["vehicles"])

    prompt = st.chat_input(
        "Ask DriveWise AI about your vehicle requirements..."
    )

    if "pending_query" in st.session_state:
        prompt = st.session_state.pop("pending_query")

    if prompt:

        st.session_state.chat_messages.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):
            st.write(prompt)

        with st.chat_message("assistant"):

            with st.spinner("Analyzing your requirements..."):

                message, results = process_ai_query(prompt, df)

                st.markdown(message)

                if not results.empty:
                    st.markdown("#### Recommended Vehicles")
                    display_vehicle_cards(results)

                st.session_state.chat_messages.append({
                    "role": "assistant",
                    "content": message,
                    "vehicles": results.copy()
                })

                st.session_state.last_recommendations = results.copy()

                st.session_state.customer_history.append({
                    "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
                    "query": prompt,
                    "recommendations": len(results)
                })


# ==========================================================
# PAGE 3 - BUDGET RECOMMENDATIONS
# ==========================================================

elif page == "💰 Budget Recommendations":

    display_header(
        "💰 Budget-Based Vehicle Recommendations",
        "Find the best vehicle within your purchasing budget"
    )

    with st.form("budget_form"):

        col1, col2 = st.columns(2)

        with col1:

            budget = st.number_input(
                "Maximum Budget (INR)",
                min_value=10000,
                max_value=100000000,
                value=1000000,
                step=50000
            )

            vehicle_type = st.selectbox(
                "Vehicle Category",
                ["All", "Car", "Bike"]
            )

            fuel_options = [
                "All"
            ] + sorted(df["fuel_type"].dropna().unique().tolist())

            fuel_type = st.selectbox(
                "Fuel Preference",
                fuel_options
            )

        with col2:

            transmission_options = [
                "All"
            ] + sorted(
                df["transmission"].dropna().unique().tolist()
            )

            transmission = st.selectbox(
                "Transmission",
                transmission_options
            )

            top_n = st.slider(
                "Number of Recommendations",
                1,
                10,
                5
            )

            prioritize_mileage = st.checkbox(
                "Prioritize mileage"
            )

            prioritize_safety = st.checkbox(
                "Prioritize safety"
            )

        submitted = st.form_submit_button(
            "🚀 Generate Recommendations",
            use_container_width=True
        )

    if submitted:

        results = recommend_vehicles(
            data=df,
            budget=budget,
            vehicle_type=vehicle_type,
            fuel_type=fuel_type,
            transmission=transmission,
            top_n=top_n,
            prioritize_mileage=prioritize_mileage,
            prioritize_safety=prioritize_safety
        )

        st.session_state.last_recommendations = results.copy()

        if results.empty:

            st.warning(
                "No vehicles match your selected filters. "
                "Try increasing your budget."
            )

        else:

            st.success(
                f"Found {len(results)} suitable vehicles."
            )

            display_vehicle_cards(results)

            recommendation_chart(results)

            st.markdown("### Detailed Recommendation Table")

            show_dataframe(results)


# ==========================================================
# PAGE 4 - EXPLORE CARS
# ==========================================================

elif page == "🚘 Explore Cars":

    display_header(
        "🚘 Explore Cars",
        "Discover cars from different automobile manufacturers"
    )

    cars = df[
        df["vehicle_type"].str.lower() == "car"
    ].copy()

    if cars.empty:
        st.warning("No car records are available.")
    else:

        col1, col2, col3 = st.columns(3)

        maximum = max(
            100000,
            int(cars["price"].max())
        )

        with col1:
            budget = st.slider(
                "Maximum Budget (INR)",
                100000,
                maximum,
                min(1500000, maximum),
                step=50000
            )

        with col2:
            fuel_options = ["All"] + sorted(
                cars["fuel_type"].dropna().unique().tolist()
            )

            fuel = st.selectbox(
                "Fuel Type",
                fuel_options
            )

        with col3:
            transmission_options = ["All"] + sorted(
                cars["transmission"].dropna().unique().tolist()
            )

            transmission = st.selectbox(
                "Transmission",
                transmission_options
            )

        brands = ["All"] + sorted(
            cars["brand"].dropna().unique().tolist()
        )

        brand = st.selectbox(
            "Select Brand",
            brands
        )

        search = st.text_input(
            "Search Car by Brand or Model"
        )

        cars = cars[cars["price"] <= budget]

        if fuel != "All":
            cars = cars[cars["fuel_type"] == fuel]

        if transmission != "All":
            cars = cars[cars["transmission"] == transmission]

        if brand != "All":
            cars = cars[cars["brand"] == brand]

        if search:
            mask = (
                cars["brand"].str.contains(search, case=False, na=False)
                | cars["model"].str.contains(search, case=False, na=False)
            )
            cars = cars[mask]

        st.success(f"{len(cars)} cars found.")

        display_vehicle_cards(cars)


# ==========================================================
# PAGE 5 - EXPLORE BIKES
# ==========================================================

elif page == "🏍️ Explore Bikes":

    display_header(
        "🏍️ Explore Bikes",
        "Find motorcycles and scooters according to your needs"
    )

    bikes = df[
        df["vehicle_type"].str.lower() == "bike"
    ].copy()

    if bikes.empty:
        st.warning("No bike records are available.")
    else:

        col1, col2 = st.columns(2)

        maximum = max(
            20000,
            int(bikes["price"].max())
        )

        with col1:
            budget = st.slider(
                "Maximum Budget (INR)",
                20000,
                maximum,
                min(250000, maximum),
                step=10000
            )

        with col2:
            fuel_options = ["All"] + sorted(
                bikes["fuel_type"].dropna().unique().tolist()
            )

            fuel = st.selectbox(
                "Fuel Type",
                fuel_options
            )

        search = st.text_input(
            "Search Bike or Scooter"
        )

        bikes = bikes[bikes["price"] <= budget]

        if fuel != "All":
            bikes = bikes[bikes["fuel_type"] == fuel]

        if search:
            mask = (
                bikes["brand"].str.contains(search, case=False, na=False)
                | bikes["model"].str.contains(search, case=False, na=False)
            )
            bikes = bikes[mask]

        st.success(f"{len(bikes)} bikes found.")

        display_vehicle_cards(bikes)


# ==========================================================
# PAGE 6 - VEHICLE COMPARISON
# ==========================================================

elif page == "⚖️ Compare Vehicles":

    display_header(
        "⚖️ Vehicle Comparison Center",
        "Compare multiple vehicles before making your decision"
    )

    vehicle_labels = {
        row["vehicle_id"]: (
            f'{row["brand"]} {row["model"]} '
            f'({row["vehicle_id"]})'
        )
        for _, row in df.iterrows()
    }

    selected = st.multiselect(
        "Select Vehicles to Compare",
        options=list(vehicle_labels.keys()),
        format_func=lambda value: vehicle_labels[value],
        max_selections=5
    )

    if st.button(
        "Compare Selected Vehicles",
        use_container_width=True
    ):

        if len(selected) < 2:
            st.warning("Please select at least two vehicles.")

        else:

            result = df[
                df["vehicle_id"].isin(selected)
            ].copy()

            st.markdown("### Comparison Results")

            comparison_columns = [
                "vehicle_id",
                "brand",
                "model",
                "vehicle_type",
                "price",
                "fuel_type",
                "transmission",
                "mileage",
                "safety_rating",
                "maintenance_cost"
            ]

            show_dataframe(
                result[
                    [
                        column for column in comparison_columns
                        if column in result.columns
                    ]
                ]
            )

            cheapest = result.loc[
                result["price"].idxmin()
            ]

            col1, col2, col3 = st.columns(3)

            with col1:
                st.metric(
                    "Lowest Price",
                    format_price(cheapest["price"])
                )

            with col2:
                st.metric(
                    "Average Price",
                    format_price(result["price"].mean())
                )

            with col3:
                st.metric(
                    "Vehicles Compared",
                    len(result)
                )

            comparison_chart(result)


# ==========================================================
# PAGE 7 - ELECTRIC VEHICLES
# ==========================================================

elif page == "🔋 Electric Vehicles":

    display_header(
        "🔋 Electric Vehicle Explorer",
        "Explore electric cars, scooters and motorcycles"
    )

    ev = df[
        df["fuel_type"].str.lower().str.contains(
            "electric|ev", regex=True, na=False
        )
    ].copy()

    col1, col2 = st.columns(2)

    with col1:
        metric_card(
            "AVAILABLE ELECTRIC VEHICLES",
            len(ev)
        )

    with col2:
        metric_card(
            "AVERAGE EV PRICE",
            format_price(ev["price"].mean()) if not ev.empty else "N/A"
        )

    st.markdown("### Available Electric Vehicles")

    display_vehicle_cards(ev)

    if not ev.empty:
        price_mileage_chart(ev)


# ==========================================================
# PAGE 8 - EMI CALCULATOR
# ==========================================================

elif page == "💳 EMI Calculator":

    display_header(
        "💳 Vehicle EMI Calculator",
        "Estimate your monthly vehicle loan payments"
    )

    col1, col2 = st.columns(2)

    with col1:

        vehicle_price = st.number_input(
            "Vehicle Price (INR)",
            min_value=10000,
            value=800000,
            step=10000
        )

        down_percentage = st.slider(
            "Down Payment Percentage",
            0,
            100,
            20
        )

    with col2:

        interest_rate = st.number_input(
            "Annual Interest Rate (%)",
            min_value=0.0,
            max_value=40.0,
            value=9.0,
            step=0.25
        )

        tenure = st.slider(
            "Loan Tenure (Years)",
            1,
            10,
            5
        )

    down_payment = calculate_down_payment(
        vehicle_price,
        down_percentage
    )

    loan_amount = calculate_loan_amount(
        vehicle_price,
        down_payment
    )

    emi = calculate_emi(
        loan_amount,
        interest_rate,
        tenure
    )

    total_payment = emi * tenure * 12

    total_interest = total_payment - loan_amount

    st.divider()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        metric_card(
            "DOWN PAYMENT",
            format_price(down_payment)
        )

    with col2:
        metric_card(
            "LOAN AMOUNT",
            format_price(loan_amount)
        )

    with col3:
        metric_card(
            "MONTHLY EMI",
            format_price(emi)
        )

    with col4:
        metric_card(
            "TOTAL INTEREST",
            format_price(total_interest)
        )

    st.markdown("### Estimated Ownership Cost")

    col1, col2, col3 = st.columns(3)

    with col1:
        annual_maintenance = st.number_input(
            "Annual Maintenance Cost (INR)",
            min_value=0,
            value=10000
        )

    with col2:
        annual_fuel = st.number_input(
            "Annual Fuel / Charging Cost (INR)",
            min_value=0,
            value=20000
        )

    with col3:
        annual_insurance = st.number_input(
            "Annual Insurance Cost (INR)",
            min_value=0,
            value=12000
        )

    ownership = calculate_ownership_cost(
        vehicle_price,
        annual_maintenance,
        annual_fuel,
        annual_insurance,
        5
    )

    st.success(
        "Estimated 5-Year Ownership Cost: "
        + format_price(ownership)
    )

    st.caption(
        "Illustrative estimate only. Actual loan terms, insurance, "
        "taxes, fuel costs and maintenance expenses may differ."
    )


# ==========================================================
# PAGE 9 - MARKET ANALYTICS
# ==========================================================

elif page == "📊 Market Analytics":

    display_header(
        "📊 Automobile Market Analytics",
        "Explore vehicle prices, brands, mileage, popularity and safety"
    )

    tab1, tab2, tab3, tab4 = st.tabs(
        [
            "Price Analysis",
            "Brand Analysis",
            "Mileage Analysis",
            "Safety Analysis"
        ]
    )

    with tab1:
        price_chart(df)
        price_mileage_chart(df)

    with tab2:
        brand_chart(df)
        fuel_chart(df)

    with tab3:
        mileage_chart(df)

    with tab4:
        safety_chart(df)


# ==========================================================
# PAGE 10 - TOP PICKS
# ==========================================================

elif page == "⭐ Top Picks":

    display_header(
        "⭐ DriveWise AI Top Picks",
        "Discover highly ranked vehicles using recommendation scoring"
    )

    top_type = st.selectbox(
        "Vehicle Category",
        ["All", "Car", "Bike"]
    )

    top_n = st.slider(
        "Number of Top Vehicles",
        3,
        10,
        5
    )

    top = df.copy()

    if top_type != "All":
        top = top[
            top["vehicle_type"].str.lower() == top_type.lower()
        ]

    if top.empty:
        st.warning("No vehicles available for the selected category.")

    else:

        ranked = calculate_recommendation_score(top).head(top_n)

        display_vehicle_cards(ranked)

        recommendation_chart(ranked)

        st.markdown("### Top Vehicle Ranking")

        show_dataframe(ranked)


# ==========================================================
# PAGE 11 - CUSTOMER HISTORY
# ==========================================================

elif page == "📋 Customer History":

    display_header(
        "📋 Customer Recommendation History",
        "Review previous vehicle searches and AI recommendations"
    )

    history = st.session_state.customer_history

    if history:

        history_df = pd.DataFrame(history)

        st.markdown("### Search History")

        show_dataframe(history_df)

        csv_data = history_df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "⬇️ Download Customer History CSV",
            data=csv_data,
            file_name="drivewise_customer_history.csv",
            mime="text/csv"
        )

        st.metric(
            "Total Searches",
            len(history_df)
        )

        st.metric(
            "Total Recommended Vehicle Results",
            int(history_df["recommendations"].sum())
        )

    else:

        st.info(
            "No customer searches have been recorded in this session. "
            "Use the AI Vehicle Agent or Budget Recommendations page "
            "to generate recommendations."
        )


# ==========================================================
# 13. GLOBAL FOOTER
# ==========================================================

display_footer()