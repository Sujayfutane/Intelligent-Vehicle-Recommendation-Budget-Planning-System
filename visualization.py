import plotly.express as px
import plotly.graph_objects as go

import pandas as pd


# =====================================================
# DRIVEWISE AI - VISUALIZATION MODULE
# =====================================================


# =====================================================
# PRICE DISTRIBUTION
# =====================================================

def create_price_chart(df):

    fig = px.histogram(

        df,

        x="price",

        color="vehicle_type",

        nbins=20,

        title="Vehicle Price Distribution",

        labels={

            "price": "Vehicle Price (INR)",

            "vehicle_type": "Vehicle Type"

        }

    )

    fig.update_layout(

        template="plotly_dark",

        xaxis_title="Price (INR)",

        yaxis_title="Number of Vehicles",

        height=400

    )

    return fig


# =====================================================
# BRAND ANALYSIS
# =====================================================

def create_brand_chart(df):

    brand_data = (

        df.groupby("brand")

        .size()

        .reset_index(name="vehicle_count")

        .sort_values(
            "vehicle_count",
            ascending=False
        )

    )

    fig = px.bar(

        brand_data,

        x="brand",

        y="vehicle_count",

        color="vehicle_count",

        title="Brand-Wise Vehicle Distribution",

        text="vehicle_count"

    )

    fig.update_layout(

        template="plotly_dark",

        xaxis_title="Vehicle Brand",

        yaxis_title="Number of Vehicles",

        height=400

    )

    return fig


# =====================================================
# FUEL TYPE DISTRIBUTION
# =====================================================

def create_fuel_chart(df):

    fuel_data = (

        df["fuel_type"]

        .value_counts()

        .reset_index()

    )

    fuel_data.columns = [

        "fuel_type",

        "count"

    ]

    fig = px.pie(

        fuel_data,

        names="fuel_type",

        values="count",

        hole=0.45,

        title="Vehicle Fuel Type Distribution"

    )

    fig.update_layout(

        template="plotly_dark",

        height=400

    )

    return fig


# =====================================================
# MILEAGE COMPARISON
# =====================================================

def create_mileage_chart(df):

    fig = px.bar(

        df,

        x="model",

        y="mileage",

        color="brand",

        hover_data=[

            "price",

            "fuel_type",

            "vehicle_type"

        ],

        title="Vehicle Mileage Comparison"

    )

    fig.update_layout(

        template="plotly_dark",

        xaxis_title="Vehicle Model",

        yaxis_title="Mileage / Range",

        height=450

    )

    return fig


# =====================================================
# SAFETY ANALYSIS
# =====================================================

def create_safety_chart(df):

    safety_data = (

        df.groupby("brand")["safety_rating"]

        .mean()

        .reset_index()

    )

    fig = px.bar(

        safety_data,

        x="brand",

        y="safety_rating",

        color="safety_rating",

        title="Average Safety Rating by Brand",

        text_auto=".1f"

    )

    fig.update_layout(

        template="plotly_dark",

        yaxis_title="Average Safety Rating",

        height=400

    )

    return fig


# =====================================================
# PRICE VS MILEAGE
# =====================================================

def create_price_mileage_chart(df):

    fig = px.scatter(

        df,

        x="price",

        y="mileage",

        color="vehicle_type",

        size="popularity_score",

        hover_name="model",

        hover_data=[

            "brand",

            "fuel_type",

            "safety_rating"

        ],

        title="Vehicle Price vs Mileage Analysis"

    )

    fig.update_layout(

        template="plotly_dark",

        xaxis_title="Vehicle Price (INR)",

        yaxis_title="Mileage / Range",

        height=450

    )

    return fig


# =====================================================
# POPULARITY ANALYSIS
# =====================================================

def create_popularity_chart(df):

    popularity = df.sort_values(

        "popularity_score",

        ascending=True

    )

    fig = px.bar(

        popularity,

        x="popularity_score",

        y="model",

        color="brand",

        orientation="h",

        title="Vehicle Popularity Analysis"

    )

    fig.update_layout(

        template="plotly_dark",

        xaxis_title="Popularity Score",

        yaxis_title="Vehicle Model",

        height=500

    )

    return fig


# =====================================================
# RECOMMENDATION SCORE CHART
# =====================================================

def create_recommendation_chart(df):

    if df.empty or "recommendation_score" not in df.columns:

        return go.Figure()

    fig = px.bar(

        df,

        x="model",

        y="recommendation_score",

        color="brand",

        text="recommendation_score",

        title="AI Vehicle Recommendation Scores"

    )

    fig.update_layout(

        template="plotly_dark",

        xaxis_title="Vehicle Model",

        yaxis_title="Recommendation Score",

        yaxis_range=[0, 100],

        height=400

    )

    return fig


# =====================================================
# VEHICLE COMPARISON CHART
# =====================================================

def create_comparison_chart(df):

    if df.empty:

        return go.Figure()

    fig = go.Figure()

    fig.add_trace(

        go.Bar(

            x=df["model"],

            y=df["price"],

            name="Price"

        )

    )

    fig.update_layout(

        title="Vehicle Price Comparison",

        template="plotly_dark",

        xaxis_title="Vehicle",

        yaxis_title="Price (INR)",

        height=400

    )

    return fig


# =====================================================
# DASHBOARD SUMMARY
# =====================================================

def create_dashboard_charts(df):

    return {

        "price_chart": create_price_chart(df),

        "brand_chart": create_brand_chart(df),

        "fuel_chart": create_fuel_chart(df),

        "mileage_chart": create_mileage_chart(df),

        "safety_chart": create_safety_chart(df),

        "price_mileage_chart": create_price_mileage_chart(df),

        "popularity_chart": create_popularity_chart(df)

    }