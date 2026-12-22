from modules.recommendation_engine import (
    get_recommendation_engine
)

from modules.vehicle_comparison import (
    get_comparison_engine
)

from modules.data_manager import (
    get_project_data
)


print("\n========================================")

print("          DRIVEWISE AI")

print("       SYSTEM INTEGRATION TEST")

print("========================================")


# 1. Dataset

df = get_project_data()

print("\nTotal Vehicles:", len(df))


# 2. Recommendation Engine

engine = get_recommendation_engine()

recommendations = engine.recommend(

    budget=1000000,

    vehicle_type="Car",

    preferences={

        "high_mileage": True,

        "safety": True,

        "family": True

    },

    top_n=5

)

print("\nTOP AI RECOMMENDATIONS")

if recommendations.empty:

    print("No matching vehicles.")

else:

    print(

        recommendations[

            [
                "brand",

                "model",

                "price",

                "mileage",

                "recommendation_score"

            ]

        ].to_string(index=False)

    )


# 3. Vehicle Comparison

comparison = get_comparison_engine()

result = comparison.compare_vehicles(

    ["CAR001", "CAR003", "CAR005"]

)

print("\nVEHICLE COMPARISON")

print(result.to_string(index=False))


# 4. Visualization

from modules.visualization import (
    create_dashboard_charts
)

charts = create_dashboard_charts(df)

print("\nVISUALIZATION TEST")

for name in charts:

    print(name, "created successfully")


print("\n========================================")

print("ALL MODULES TESTED")

print("========================================")