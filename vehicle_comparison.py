import pandas as pd

from modules.data_manager import get_project_data


# =====================================================
# DRIVEWISE AI - VEHICLE COMPARISON
# =====================================================

class VehicleComparison:

    def __init__(self):

        self.df = get_project_data()

    # =================================================
    # GET VEHICLE INFORMATION
    # =================================================

    def get_vehicle(self, vehicle_id):

        result = self.df[
            self.df["vehicle_id"] == vehicle_id
        ]

        if result.empty:

            return None

        return result.iloc[0]

    # =================================================
    # COMPARE VEHICLES
    # =================================================

    def compare_vehicles(self, vehicle_ids):

        if not vehicle_ids:

            return pd.DataFrame()

        vehicles = self.df[
            self.df["vehicle_id"].isin(vehicle_ids)
        ].copy()

        if vehicles.empty:

            return pd.DataFrame()

        comparison_columns = [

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

            "popularity_score"

        ]

        return vehicles[
            comparison_columns
        ].reset_index(drop=True)

    # =================================================
    # PRICE DIFFERENCE
    # =================================================

    def price_analysis(self, vehicle_ids):

        vehicles = self.compare_vehicles(
            vehicle_ids
        )

        if vehicles.empty:

            return {}

        cheapest = vehicles.loc[
            vehicles["price"].idxmin()
        ]

        expensive = vehicles.loc[
            vehicles["price"].idxmax()
        ]

        return {

            "cheapest_vehicle": (
                cheapest["brand"]
                + " "
                + cheapest["model"]
            ),

            "cheapest_price": cheapest["price"],

            "most_expensive_vehicle": (
                expensive["brand"]
                + " "
                + expensive["model"]
            ),

            "most_expensive_price": (
                expensive["price"]
            ),

            "price_difference": (
                expensive["price"]
                - cheapest["price"]
            )

        }

    # =================================================
    # BEST MILEAGE
    # =================================================

    def best_mileage(self, vehicle_ids):

        vehicles = self.compare_vehicles(
            vehicle_ids
        )

        if vehicles.empty:

            return None

        best = vehicles.loc[
            vehicles["mileage"].idxmax()
        ]

        return {

            "vehicle": (
                best["brand"]
                + " "
                + best["model"]
            ),

            "mileage": best["mileage"]

        }

    # =================================================
    # BEST SAFETY
    # =================================================

    def best_safety(self, vehicle_ids):

        vehicles = self.compare_vehicles(
            vehicle_ids
        )

        if vehicles.empty:

            return None

        best = vehicles.loc[
            vehicles["safety_rating"].idxmax()
        ]

        return {

            "vehicle": (
                best["brand"]
                + " "
                + best["model"]
            ),

            "safety_rating": best["safety_rating"]

        }

    # =================================================
    # BEST MAINTENANCE VALUE
    # =================================================

    def best_maintenance(self, vehicle_ids):

        vehicles = self.compare_vehicles(
            vehicle_ids
        )

        if vehicles.empty:

            return None

        best = vehicles.loc[
            vehicles["maintenance_cost"].idxmin()
        ]

        return {

            "vehicle": (
                best["brand"]
                + " "
                + best["model"]
            ),

            "maintenance_cost": (
                best["maintenance_cost"]
            )

        }

    # =================================================
    # COMPLETE COMPARISON SUMMARY
    # =================================================

    def comparison_summary(self, vehicle_ids):

        vehicles = self.compare_vehicles(
            vehicle_ids
        )

        if vehicles.empty:

            return {
                "message": "No vehicles selected."
            }

        return {

            "total_vehicles": len(vehicles),

            "price_analysis": self.price_analysis(
                vehicle_ids
            ),

            "best_mileage": self.best_mileage(
                vehicle_ids
            ),

            "best_safety": self.best_safety(
                vehicle_ids
            ),

            "best_maintenance": self.best_maintenance(
                vehicle_ids
            )

        }


# =====================================================
# INITIALIZE COMPARISON MODULE
# =====================================================

def get_comparison_engine():

    return VehicleComparison()


# =====================================================
# TESTING
# =====================================================

if __name__ == "__main__":

    comparison = get_comparison_engine()

    selected_vehicles = [
        "CAR001",
        "CAR003",
        "CAR005"
    ]

    result = comparison.compare_vehicles(
        selected_vehicles
    )

    print("\nDRIVEWISE AI - VEHICLE COMPARISON")

    print("=" * 60)

    print(result.to_string(index=False))

    print("\nCOMPARISON SUMMARY")

    summary = comparison.comparison_summary(
        selected_vehicles
    )

    for key, value in summary.items():

        print(key, ":", value)