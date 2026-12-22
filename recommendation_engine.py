import pandas as pd
import numpy as np

from sklearn.preprocessing import MinMaxScaler

from modules.data_manager import get_project_data


# =====================================================
# DRIVEWISE AI - ML RECOMMENDATION ENGINE
# =====================================================

class VehicleRecommendationEngine:

    def __init__(self):

        self.df = get_project_data()

        self.scaler = MinMaxScaler()

    # =================================================
    # NORMALIZE VEHICLE FEATURES
    # =================================================

    def normalize_features(self, df):

        df = df.copy()

        features = [
            "price",
            "mileage",
            "maintenance_cost",
            "safety_rating",
            "popularity_score"
        ]

        normalized = self.scaler.fit_transform(
            df[features]
        )

        normalized_df = pd.DataFrame(
            normalized,
            columns=[
                "normalized_price",
                "normalized_mileage",
                "normalized_maintenance",
                "normalized_safety",
                "normalized_popularity"
            ],
            index=df.index
        )

        return pd.concat(
            [df, normalized_df],
            axis=1
        )

    # =================================================
    # CALCULATE RECOMMENDATION SCORE
    # =================================================

    def calculate_recommendation_score(
        self,
        df,
        preferences=None
    ):

        df = df.copy()

        if df.empty:

            return df

        if preferences is None:

            preferences = {}

        df = self.normalize_features(df)

        # Default weights

        weights = {

            "price": 0.20,

            "mileage": 0.25,

            "maintenance": 0.15,

            "safety": 0.25,

            "popularity": 0.15

        }

        # Adjust weights according to customer preferences

        if preferences.get("high_mileage"):

            weights["mileage"] = 0.40

        if preferences.get("safety"):

            weights["safety"] = 0.40

        if preferences.get("low_maintenance"):

            weights["maintenance"] = 0.35

        if preferences.get("popular"):

            weights["popularity"] = 0.30

        if preferences.get("family"):

            weights["safety"] = max(
                weights["safety"], 0.30
            )

        total_weight = sum(weights.values())

        weights = {
            key: value / total_weight
            for key, value in weights.items()
        }

        # Lower price is better

        df["price_score"] = (
            1 - df["normalized_price"]
        )

        # Higher mileage is better

        df["mileage_score"] = (
            df["normalized_mileage"]
        )

        # Lower maintenance is better

        df["maintenance_score"] = (
            1 - df["normalized_maintenance"]
        )

        # Higher safety is better

        df["safety_score"] = (
            df["normalized_safety"]
        )

        # Higher popularity is better

        df["popularity_score_normalized"] = (
            df["normalized_popularity"]
        )

        # Weighted recommendation

        df["recommendation_score"] = (

            df["price_score"] * weights["price"]

            + df["mileage_score"] * weights["mileage"]

            + df["maintenance_score"] * weights["maintenance"]

            + df["safety_score"] * weights["safety"]

            + df["popularity_score_normalized"] * weights["popularity"]

        ) * 100

        # Family preference

        if preferences.get("family"):

            df.loc[
                df["seating_capacity"] < 5,
                "recommendation_score"
            ] *= 0.70

        df["recommendation_score"] = (
            df["recommendation_score"]
            .clip(0, 100)
            .round(2)
        )

        return df.sort_values(
            "recommendation_score",
            ascending=False
        ).reset_index(drop=True)

    # =================================================
    # MAIN RECOMMENDATION FUNCTION
    # =================================================

    def recommend(

        self,

        budget,

        vehicle_type="All",

        fuel_type="All",

        transmission="All",

        preferences=None,

        top_n=5

    ):

        df = self.df.copy()

        # Budget filtering

        if budget is not None:

            df = df[
                df["price"] <= budget
            ]

        # Vehicle type

        if vehicle_type != "All":

            df = df[
                df["vehicle_type"].str.lower()
                == vehicle_type.lower()
            ]

        # Fuel type

        if fuel_type != "All":

            df = df[
                df["fuel_type"].str.lower()
                == fuel_type.lower()
            ]

        # Transmission

        if transmission != "All":

            df = df[
                df["transmission"].str.lower()
                == transmission.lower()
            ]

        if df.empty:

            return df

        ranked = self.calculate_recommendation_score(
            df,
            preferences
        )

        return ranked.head(top_n)

    # =================================================
    # TOP VALUE VEHICLES
    # =================================================

    def best_value_vehicles(self, top_n=10):

        return self.calculate_recommendation_score(
            self.df
        ).head(top_n)

    # =================================================
    # VEHICLE CATEGORY ANALYSIS
    # =================================================

    def category_recommendations(self, category):

        df = self.df[
            self.df["body_type"].str.lower()
            == category.lower()
        ]

        if df.empty:

            return df

        return self.calculate_recommendation_score(
            df
        )


# =====================================================
# INITIALIZE ENGINE
# =====================================================

def get_recommendation_engine():

    return VehicleRecommendationEngine()


# =====================================================
# TESTING
# =====================================================

if __name__ == "__main__":

    engine = get_recommendation_engine()

    results = engine.recommend(

        budget=1000000,

        vehicle_type="Car",

        fuel_type="All",

        preferences={

            "high_mileage": True,

            "safety": True,

            "family": True,

            "low_maintenance": True

        },

        top_n=5

    )

    print("\nDRIVEWISE AI - TOP RECOMMENDATIONS")

    print("=" * 60)

    if results.empty:

        print("No matching vehicles found.")

    else:

        print(

            results[

                [
                    "brand",
                    "model",
                    "price",
                    "mileage",
                    "safety_rating",
                    "recommendation_score"

                ]

            ].to_string(index=False)

        )