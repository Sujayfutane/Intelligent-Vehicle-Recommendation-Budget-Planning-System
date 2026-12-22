from modules.data_manager import (
    get_project_data,
    get_vehicle_statistics,
    filter_by_budget,
    get_filter_options
)

print("\n================================")
print("       DRIVEWISE AI")
print("       DATA TESTING")
print("================================")

# Load dataset
df = get_project_data()

print("\nDATASET LOADED SUCCESSFULLY")

print("\nTotal Vehicle Records:", len(df))

# Display records
print("\nVEHICLE DATA")

print(
    df[
        ["brand", "model", "vehicle_type", "price"]
    ].to_string(index=False)
)

# Statistics
statistics = get_vehicle_statistics(df)

print("\nVEHICLE STATISTICS")

for key, value in statistics.items():

    print(key, ":", value)

# Budget filtering
filtered = filter_by_budget(
    df,
    min_budget=0,
    max_budget=800000
)

print("\nVEHICLES UNDER ₹8 LAKH")

print(
    filtered[
        ["brand", "model", "price"]
    ].to_string(index=False)
)

# Filter options
options = get_filter_options(df)

print("\nAVAILABLE BRANDS")

print(options["brands"])

print("\n================================")
print("DATA TESTING COMPLETED")
print("================================")