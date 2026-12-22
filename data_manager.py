import os
import pandas as pd
import numpy as np


# =====================================================
# DRIVEWISE AI - DATA MANAGEMENT MODULE
# =====================================================

BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

DATASET_DIR = os.path.join(BASE_DIR, "dataset")


# =====================================================
# REQUIRED DATASET COLUMNS
# =====================================================

REQUIRED_COLUMNS = [
    "vehicle_id",
    "brand",
    "model",
    "vehicle_type",
    "body_type",
    "price",
    "fuel_type",
    "transmission",
    "mileage",
    "engine_capacity",
    "seating_capacity",
    "safety_rating",
    "maintenance_cost",
    "popularity_score",
    "launch_year"
]


# =====================================================
# LOAD INDIVIDUAL DATASET
# =====================================================

def load_dataset(filename):

    file_path = os.path.join(DATASET_DIR, filename)

    if not os.path.exists(file_path):
        raise FileNotFoundError(
            f"Dataset not found: {file_path}"
        )

    df = pd.read_csv(file_path)

    return df


# =====================================================
# CLEAN VEHICLE DATA
# =====================================================

def clean_vehicle_data(df):

    df = df.copy()

    # Remove duplicate records
    df.drop_duplicates(
        subset=["vehicle_id"],
        keep="last",
        inplace=True
    )

    # Clean text columns
    text_columns = [
        "vehicle_id",
        "brand",
        "model",
        "vehicle_type",
        "body_type",
        "fuel_type",
        "transmission"
    ]

    for column in text_columns:

        if column in df.columns:

            df[column] = (
                df[column]
                .fillna("Unknown")
                .astype(str)
                .str.strip()
            )

    # Numeric columns
    numeric_columns = [
        "price",
        "mileage",
        "engine_capacity",
        "seating_capacity",
        "safety_rating",
        "maintenance_cost",
        "popularity_score",
        "launch_year"
    ]

    for column in numeric_columns:

        if column in df.columns:

            df[column] = pd.to_numeric(
                df[column],
                errors="coerce"
            )

            df[column] = df[column].fillna(
                df[column].median()
            )

    # Remove invalid prices
    df = df[df["price"] > 0]

    # Remove invalid vehicle IDs
    df = df[
        df["vehicle_id"].notna()
        & (df["vehicle_id"] != "Unknown")
    ]

    df.reset_index(
        drop=True,
        inplace=True
    )

    return df


# =====================================================
# LOAD ALL VEHICLES
# =====================================================

def load_all_vehicles():

    cars = load_dataset("cars.csv")

    bikes = load_dataset("bikes.csv")

    all_vehicles = pd.concat(
        [cars, bikes],
        ignore_index=True
    )

    all_vehicles = clean_vehicle_data(
        all_vehicles
    )

    return all_vehicles


# =====================================================
# LOAD CARS
# =====================================================

def load_cars():

    cars = load_dataset("cars.csv")

    return clean_vehicle_data(cars)


# =====================================================
# LOAD BIKES
# =====================================================

def load_bikes():

    bikes = load_dataset("bikes.csv")

    return clean_vehicle_data(bikes)


# =====================================================
# FILTER VEHICLES BY BUDGET
# =====================================================

def filter_by_budget(
    df,
    min_budget=0,
    max_budget=None
):

    result = df.copy()

    result = result[
        result["price"] >= min_budget
    ]

    if max_budget is not None:

        result = result[
            result["price"] <= max_budget
        ]

    return result.reset_index(drop=True)


# =====================================================
# FILTER BY VEHICLE TYPE
# =====================================================

def filter_by_vehicle_type(
    df,
    vehicle_type
):

    if vehicle_type == "All":
        return df.copy()

    result = df[
        df["vehicle_type"].str.lower()
        == vehicle_type.lower()
    ]

    return result.reset_index(drop=True)


# =====================================================
# FILTER BY FUEL TYPE
# =====================================================

def filter_by_fuel_type(
    df,
    fuel_type
):

    if fuel_type == "All":
        return df.copy()

    result = df[
        df["fuel_type"].str.lower()
        == fuel_type.lower()
    ]

    return result.reset_index(drop=True)


# =====================================================
# FILTER BY TRANSMISSION
# =====================================================

def filter_by_transmission(
    df,
    transmission
):

    if transmission == "All":
        return df.copy()

    result = df[
        df["transmission"].str.lower()
        == transmission.lower()
    ]

    return result.reset_index(drop=True)


# =====================================================
# FILTER BY BRAND
# =====================================================

def filter_by_brand(
    df,
    brand
):

    if brand == "All":
        return df.copy()

    result = df[
        df["brand"].str.lower()
        == brand.lower()
    ]

    return result.reset_index(drop=True)


# =====================================================
# SEARCH VEHICLE
# =====================================================

def search_vehicle(
    df,
    search_text
):

    if not search_text:
        return df.copy()

    search_text = search_text.lower().strip()

    result = df[
        df["brand"].str.lower().str.contains(
            search_text,
            na=False
        )
        |
        df["model"].str.lower().str.contains(
            search_text,
            na=False
        )
    ]

    return result.reset_index(drop=True)


# =====================================================
# VEHICLE STATISTICS
# =====================================================

def get_vehicle_statistics(df):

    if df.empty:

        return {
            "total_vehicles": 0,
            "total_cars": 0,
            "total_bikes": 0,
            "average_price": 0,
            "average_mileage": 0,
            "total_brands": 0
        }

    return {

        "total_vehicles": len(df),

        "total_cars": len(
            df[df["vehicle_type"] == "Car"]
        ),

        "total_bikes": len(
            df[df["vehicle_type"] == "Bike"]
        ),

        "average_price": round(
            df["price"].mean(), 2
        ),

        "average_mileage": round(
            df["mileage"].mean(), 2
        ),

        "total_brands": df["brand"].nunique()

    }


# =====================================================
# AVAILABLE FILTER OPTIONS
# =====================================================

def get_filter_options(df):

    return {

        "brands": sorted(
            df["brand"].dropna().unique().tolist()
        ),

        "fuel_types": sorted(
            df["fuel_type"].dropna().unique().tolist()
        ),

        "vehicle_types": sorted(
            df["vehicle_type"].dropna().unique().tolist()
        ),

        "transmissions": sorted(
            df["transmission"].dropna().unique().tolist()
        ),

        "body_types": sorted(
            df["body_type"].dropna().unique().tolist()
        )

    }


# =====================================================
# SAVE CLEANED DATASET
# =====================================================

def save_cleaned_dataset(df):

    output_path = os.path.join(
        DATASET_DIR,
        "all_vehicles.csv"
    )

    df.to_csv(
        output_path,
        index=False
    )

    return output_path


# =====================================================
# DATA VALIDATION
# =====================================================

def validate_dataset(df):

    missing_columns = [
        column
        for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:

        raise ValueError(
            "Missing required columns: "
            + ", ".join(missing_columns)
        )

    return True


# =====================================================
# MAIN DATA LOADING FUNCTION
# =====================================================

def get_project_data():

    df = load_all_vehicles()

    validate_dataset(df)

    return df