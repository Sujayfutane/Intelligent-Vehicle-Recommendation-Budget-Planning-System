import re
import pandas as pd

from modules.data_manager import (
    get_project_data,
    filter_by_budget,
    filter_by_vehicle_type,
    filter_by_fuel_type,
    filter_by_transmission
)


# =====================================================
# DRIVEWISE AI - INTELLIGENT VEHICLE AGENT
# =====================================================


class DriveWiseAgent:

    def __init__(self):

        self.df = get_project_data()

        self.conversation_history = []

        self.agent_name = "DriveWise AI"

    # =================================================
    # EXTRACT BUDGET FROM CUSTOMER QUERY
    # =================================================

    def extract_budget(self, query):

        query = query.lower().replace(",", "")

        patterns = [
            r"(\d+(?:\.\d+)?)\s*(?:lakh|lakhs|lac|lacs)",
            r"(?:rs\.?|inr|₹)\s*(\d+(?:\.\d+)?)"
        ]

        for index, pattern in enumerate(patterns):

            match = re.search(pattern, query)

            if match:

                value = float(match.group(1))

                if index == 0:
                    return value * 100000

                return value

        return None

    # =================================================
    # DETECT VEHICLE TYPE
    # =================================================

    def detect_vehicle_type(self, query):

        query = query.lower()

        if any(word in query for word in [
            "bike",
            "motorcycle",
            "scooter",
            "two wheeler"
        ]):

            return "Bike"

        if any(word in query for word in [
            "car",
            "suv",
            "sedan",
            "hatchback",
            "family vehicle"
        ]):

            return "Car"

        return "All"

    # =================================================
    # DETECT FUEL TYPE
    # =================================================

    def detect_fuel_type(self, query):

        query = query.lower()

        fuel_types = {

            "Petrol": ["petrol", "gasoline"],

            "Diesel": ["diesel"],

            "Electric": ["electric", "ev"],

            "Hybrid": ["hybrid"]

        }

        for fuel, keywords in fuel_types.items():

            if any(word in query for word in keywords):

                return fuel

        return "All"

    # =================================================
    # DETECT TRANSMISSION
    # =================================================

    def detect_transmission(self, query):

        query = query.lower()

        if "automatic" in query or "auto" in query:

            return "Automatic"

        if "manual" in query:

            return "Manual"

        return "All"

    # =================================================
    # DETECT CUSTOMER PREFERENCES
    # =================================================

    def detect_preferences(self, query):

        query = query.lower()

        preferences = {

            "high_mileage": any(
                word in query
                for word in [
                    "mileage",
                    "fuel efficient",
                    "fuel efficiency",
                    "economical"
                ]
            ),

            "family": any(
                word in query
                for word in [
                    "family",
                    "family use",
                    "family car"
                ]
            ),

            "safety": any(
                word in query
                for word in [
                    "safety",
                    "safe",
                    "secure"
                ]
            ),

            "low_maintenance": any(
                word in query
                for word in [
                    "maintenance",
                    "low cost",
                    "cheap service"
                ]
            ),

            "popular": any(
                word in query
                for word in [
                    "popular",
                    "best selling",
                    "trending"
                ]
            )

        }

        return preferences

    # =================================================
    # CUSTOMER REQUIREMENT EXTRACTION
    # =================================================

    def understand_customer(self, query):

        return {

            "budget": self.extract_budget(query),

            "vehicle_type": self.detect_vehicle_type(
                query
            ),

            "fuel_type": self.detect_fuel_type(
                query
            ),

            "transmission": self.detect_transmission(
                query
            ),

            "preferences": self.detect_preferences(
                query
            )

        }

    # =================================================
    # VEHICLE RECOMMENDATION
    # =================================================

    def recommend_vehicles(self, requirements):

        df = self.df.copy()

        budget = requirements["budget"]

        vehicle_type = requirements["vehicle_type"]

        fuel_type = requirements["fuel_type"]

        transmission = requirements["transmission"]

        # Budget filtering

        if budget is not None:

            df = filter_by_budget(
                df,
                max_budget=budget
            )

        # Vehicle type filtering

        if vehicle_type != "All":

            df = filter_by_vehicle_type(
                df,
                vehicle_type
            )

        # Fuel filtering

        if fuel_type != "All":

            df = filter_by_fuel_type(
                df,
                fuel_type
            )

        # Transmission filtering

        if transmission != "All":

            df = filter_by_transmission(
                df,
                transmission
            )

        return df

    # =================================================
    # CALCULATE RECOMMENDATION SCORE
    # =================================================

    def calculate_scores(self, df, preferences):

        df = df.copy()

        if df.empty:

            return df

        df["recommendation_score"] = 50.0

        # Mileage preference

        if preferences["high_mileage"]:

            max_mileage = max(
                df["mileage"].max(),
                1
            )

            df["recommendation_score"] += (
                df["mileage"] / max_mileage
            ) * 20

        # Safety preference

        if preferences["safety"]:

            df["recommendation_score"] += (
                df["safety_rating"] / 5
            ) * 15

        # Maintenance preference

        if preferences["low_maintenance"]:

            max_maintenance = max(
                df["maintenance_cost"].max(),
                1
            )

            df["recommendation_score"] += (
                1 - (
                    df["maintenance_cost"]
                    / max_maintenance
                )
            ) * 10

        # Popularity preference

        if preferences["popular"]:

            df["recommendation_score"] += (
                df["popularity_score"] / 100
            ) * 5

        # Family preference

        if preferences["family"]:

            df["recommendation_score"] += (
                df["seating_capacity"] >= 5
            ) * 10

        df["recommendation_score"] = (
            df["recommendation_score"]
            .clip(0, 100)
            .round(2)
        )

        df = df.sort_values(
            by="recommendation_score",
            ascending=False
        )

        return df.reset_index(drop=True)

    # =================================================
    # GENERATE VEHICLE EXPLANATION
    # =================================================

    def explain_vehicle(self, vehicle, preferences):

        reasons = []

        if preferences["high_mileage"]:

            reasons.append(
                f"Offers {vehicle['mileage']} "
                "km/l or km per charge as recorded."
            )

        if preferences["safety"]:

            reasons.append(
                f"Safety rating: "
                f"{vehicle['safety_rating']}/5."
            )

        if preferences["low_maintenance"]:

            reasons.append(
                "Estimated annual maintenance: "
                f"₹{vehicle['maintenance_cost']:,.0f}."
            )

        if preferences["family"]:

            if vehicle["seating_capacity"] >= 5:

                reasons.append(
                    "Suitable seating capacity "
                    "for family requirements."
                )

        if preferences["popular"]:

            reasons.append(
                "Has a popularity score of "
                f"{vehicle['popularity_score']}."
            )

        if not reasons:

            reasons.append(
                "This vehicle matches your "
                "budget and selected requirements."
            )

        return " ".join(reasons)

    # =================================================
    # AI AGENT RESPONSE
    # =================================================

    def generate_response(self, query):

        requirements = self.understand_customer(
            query
        )

        results = self.recommend_vehicles(
            requirements
        )

        if results.empty:

            return {

                "status": "no_results",

                "message": (
                    "I could not find vehicles matching "
                    "all your requirements. Try increasing "
                    "your budget or changing your preferences."
                ),

                "requirements": requirements,

                "vehicles": pd.DataFrame()

            }

        results = self.calculate_scores(
            results,
            requirements["preferences"]
        )

        results["ai_explanation"] = results.apply(
            lambda row: self.explain_vehicle(
                row,
                requirements["preferences"]
            ),
            axis=1
        )

        self.conversation_history.append({

            "customer_query": query,

            "requirements": requirements,

            "recommended_count": len(results)

        })

        return {

            "status": "success",

            "message": (
                f"I found {len(results)} vehicles "
                "matching your requirements."
            ),

            "requirements": requirements,

            "vehicles": results

        }


# =====================================================
# INITIALIZE AGENT
# =====================================================

def get_ai_agent():

    return DriveWiseAgent()


# =====================================================
# SIMPLE TEST FUNCTION
# =====================================================

if __name__ == "__main__":

    agent = get_ai_agent()

    query = (
        "Suggest me a petrol family car "
        "under 10 lakh with good mileage"
    )

    response = agent.generate_response(query)

    print("\nDRIVEWISE AI AGENT")

    print("=" * 50)

    print(response["message"])

    print("\nCUSTOMER REQUIREMENTS")

    print(response["requirements"])

    print("\nRECOMMENDED VEHICLES")

    if response["status"] == "success":

        print(

            response["vehicles"][
                [
                    "brand",
                    "model",
                    "price",
                    "mileage",
                    "recommendation_score"
                ]
            ].to_string(index=False)

        )