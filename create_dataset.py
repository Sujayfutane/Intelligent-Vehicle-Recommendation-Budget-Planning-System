import os
import pandas as pd

# ==========================================
# DRIVEWISE AI - VEHICLE DATASET GENERATOR
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATASET_DIR = os.path.join(BASE_DIR, "dataset")

os.makedirs(DATASET_DIR, exist_ok=True)


# ==========================================
# CAR DATASET
# Prices are illustrative INR values.
# ==========================================

cars = [

    {
        "vehicle_id": "CAR001",
        "brand": "Maruti Suzuki",
        "model": "Swift",
        "vehicle_type": "Car",
        "body_type": "Hatchback",
        "price": 650000,
        "fuel_type": "Petrol",
        "transmission": "Manual",
        "mileage": 24.8,
        "engine_capacity": 1197,
        "seating_capacity": 5,
        "safety_rating": 3,
        "maintenance_cost": 9000,
        "popularity_score": 90,
        "launch_year": 2025
    },

    {
        "vehicle_id": "CAR002",
        "brand": "Hyundai",
        "model": "i20",
        "vehicle_type": "Car",
        "body_type": "Hatchback",
        "price": 800000,
        "fuel_type": "Petrol",
        "transmission": "Manual",
        "mileage": 20.4,
        "engine_capacity": 1197,
        "seating_capacity": 5,
        "safety_rating": 3,
        "maintenance_cost": 11000,
        "popularity_score": 85,
        "launch_year": 2025
    },

    {
        "vehicle_id": "CAR003",
        "brand": "Tata",
        "model": "Nexon",
        "vehicle_type": "Car",
        "body_type": "SUV",
        "price": 850000,
        "fuel_type": "Petrol",
        "transmission": "Manual",
        "mileage": 17.4,
        "engine_capacity": 1199,
        "seating_capacity": 5,
        "safety_rating": 5,
        "maintenance_cost": 12000,
        "popularity_score": 94,
        "launch_year": 2025
    },

    {
        "vehicle_id": "CAR004",
        "brand": "Hyundai",
        "model": "Creta",
        "vehicle_type": "Car",
        "body_type": "SUV",
        "price": 1200000,
        "fuel_type": "Petrol",
        "transmission": "Manual",
        "mileage": 17.4,
        "engine_capacity": 1497,
        "seating_capacity": 5,
        "safety_rating": 4,
        "maintenance_cost": 15000,
        "popularity_score": 96,
        "launch_year": 2025
    },

    {
        "vehicle_id": "CAR005",
        "brand": "Maruti Suzuki",
        "model": "Baleno",
        "vehicle_type": "Car",
        "body_type": "Hatchback",
        "price": 750000,
        "fuel_type": "Petrol",
        "transmission": "Automatic",
        "mileage": 22.9,
        "engine_capacity": 1197,
        "seating_capacity": 5,
        "safety_rating": 3,
        "maintenance_cost": 8500,
        "popularity_score": 88,
        "launch_year": 2025
    },

    {
        "vehicle_id": "CAR006",
        "brand": "Mahindra",
        "model": "Scorpio N",
        "vehicle_type": "Car",
        "body_type": "SUV",
        "price": 1500000,
        "fuel_type": "Diesel",
        "transmission": "Manual",
        "mileage": 15.4,
        "engine_capacity": 2184,
        "seating_capacity": 7,
        "safety_rating": 5,
        "maintenance_cost": 18000,
        "popularity_score": 91,
        "launch_year": 2025
    },

    {
        "vehicle_id": "CAR007",
        "brand": "Tata",
        "model": "Punch",
        "vehicle_type": "Car",
        "body_type": "SUV",
        "price": 600000,
        "fuel_type": "Petrol",
        "transmission": "Manual",
        "mileage": 20.1,
        "engine_capacity": 1199,
        "seating_capacity": 5,
        "safety_rating": 5,
        "maintenance_cost": 10000,
        "popularity_score": 89,
        "launch_year": 2025
    },

    {
        "vehicle_id": "CAR008",
        "brand": "Kia",
        "model": "Seltos",
        "vehicle_type": "Car",
        "body_type": "SUV",
        "price": 1100000,
        "fuel_type": "Petrol",
        "transmission": "Automatic",
        "mileage": 17.7,
        "engine_capacity": 1497,
        "seating_capacity": 5,
        "safety_rating": 4,
        "maintenance_cost": 14000,
        "popularity_score": 92,
        "launch_year": 2025
    },

    {
        "vehicle_id": "CAR009",
        "brand": "Toyota",
        "model": "Innova Hycross",
        "vehicle_type": "Car",
        "body_type": "MPV",
        "price": 1900000,
        "fuel_type": "Hybrid",
        "transmission": "Automatic",
        "mileage": 23.2,
        "engine_capacity": 1987,
        "seating_capacity": 7,
        "safety_rating": 5,
        "maintenance_cost": 16000,
        "popularity_score": 93,
        "launch_year": 2025
    },

    {
        "vehicle_id": "CAR010",
        "brand": "Tata",
        "model": "Tiago EV",
        "vehicle_type": "Car",
        "body_type": "Hatchback",
        "price": 800000,
        "fuel_type": "Electric",
        "transmission": "Automatic",
        "mileage": 250,
        "engine_capacity": 0,
        "seating_capacity": 5,
        "safety_rating": 4,
        "maintenance_cost": 7000,
        "popularity_score": 84,
        "launch_year": 2025
    }

]


# ==========================================
# BIKE DATASET
# Prices are illustrative INR values.
# ==========================================

bikes = [

    {
        "vehicle_id": "BIKE001",
        "brand": "Hero",
        "model": "Splendor Plus",
        "vehicle_type": "Bike",
        "body_type": "Commuter",
        "price": 80000,
        "fuel_type": "Petrol",
        "transmission": "Manual",
        "mileage": 70,
        "engine_capacity": 97,
        "seating_capacity": 2,
        "safety_rating": 3,
        "maintenance_cost": 3500,
        "popularity_score": 95,
        "launch_year": 2025
    },

    {
        "vehicle_id": "BIKE002",
        "brand": "Royal Enfield",
        "model": "Classic 350",
        "vehicle_type": "Bike",
        "body_type": "Cruiser",
        "price": 200000,
        "fuel_type": "Petrol",
        "transmission": "Manual",
        "mileage": 35,
        "engine_capacity": 349,
        "seating_capacity": 2,
        "safety_rating": 4,
        "maintenance_cost": 8000,
        "popularity_score": 93,
        "launch_year": 2025
    },

    {
        "vehicle_id": "BIKE003",
        "brand": "Bajaj",
        "model": "Pulsar N160",
        "vehicle_type": "Bike",
        "body_type": "Sports",
        "price": 130000,
        "fuel_type": "Petrol",
        "transmission": "Manual",
        "mileage": 45,
        "engine_capacity": 164,
        "seating_capacity": 2,
        "safety_rating": 4,
        "maintenance_cost": 5000,
        "popularity_score": 87,
        "launch_year": 2025
    },

    {
        "vehicle_id": "BIKE004",
        "brand": "TVS",
        "model": "Apache RTR 160",
        "vehicle_type": "Bike",
        "body_type": "Sports",
        "price": 125000,
        "fuel_type": "Petrol",
        "transmission": "Manual",
        "mileage": 45,
        "engine_capacity": 159,
        "seating_capacity": 2,
        "safety_rating": 4,
        "maintenance_cost": 4800,
        "popularity_score": 88,
        "launch_year": 2025
    },

    {
        "vehicle_id": "BIKE005",
        "brand": "Ather",
        "model": "450X",
        "vehicle_type": "Bike",
        "body_type": "Electric Scooter",
        "price": 150000,
        "fuel_type": "Electric",
        "transmission": "Automatic",
        "mileage": 120,
        "engine_capacity": 0,
        "seating_capacity": 2,
        "safety_rating": 4,
        "maintenance_cost": 3000,
        "popularity_score": 86,
        "launch_year": 2025
    },

    {
        "vehicle_id": "BIKE006",
        "brand": "Honda",
        "model": "Activa 6G",
        "vehicle_type": "Bike",
        "body_type": "Scooter",
        "price": 85000,
        "fuel_type": "Petrol",
        "transmission": "Automatic",
        "mileage": 50,
        "engine_capacity": 110,
        "seating_capacity": 2,
        "safety_rating": 3,
        "maintenance_cost": 4000,
        "popularity_score": 94,
        "launch_year": 2025
    }

]


# ==========================================
# CREATE DATAFRAMES
# ==========================================

cars_df = pd.DataFrame(cars)

bikes_df = pd.DataFrame(bikes)


# ==========================================
# SAVE DATASETS
# ==========================================

cars_path = os.path.join(DATASET_DIR, "cars.csv")

bikes_path = os.path.join(DATASET_DIR, "bikes.csv")

all_vehicles = pd.concat(
    [cars_df, bikes_df],
    ignore_index=True
)

all_vehicles_path = os.path.join(
    DATASET_DIR,
    "all_vehicles.csv"
)


cars_df.to_csv(cars_path, index=False)

bikes_df.to_csv(bikes_path, index=False)

all_vehicles.to_csv(
    all_vehicles_path,
    index=False
)


# ==========================================
# SUCCESS MESSAGE
# ==========================================

print("\n" + "=" * 55)

print("       DRIVEWISE AI DATASET CREATED")

print("=" * 55)

print(f"\nTotal Cars: {len(cars_df)}")

print(f"Total Bikes: {len(bikes_df)}")

print(f"Total Vehicles: {len(all_vehicles)}")

print("\nGenerated Files:")

print("1. dataset/cars.csv")

print("2. dataset/bikes.csv")

print("3. dataset/all_vehicles.csv")

print("\nDataset generation completed successfully!")

print("=" * 55)