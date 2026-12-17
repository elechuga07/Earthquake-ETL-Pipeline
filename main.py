
from datetime import date, timedelta
import pandas as pd
import os

from src.extract import extract_earthquake_data
from src.transform import transform_earthquake_data


def main():

    end_date = date.today()
    start_date = end_date - timedelta(days=7)

    print("Starting earthquake data extraction...")
    print(f"Date range: {start_date} to {end_date}")

    earthquakes = extract_earthquake_data(start_date, end_date)

    print("\nExtraction successful!")
    print(f"Total records retrieved: {len(earthquakes)}")

    transformed_earthquakes = transform_earthquake_data(earthquakes)

    print("\nTransformation successful!")
    print(f"Transformed records: {len(transformed_earthquakes)}")

    earthquake_df = pd.DataFrame(transformed_earthquakes)

    earthquake_df["time"] = pd.to_datetime(
        earthquake_df["time"],
        unit = "ms",
        utc = True
    )

    print("\n---TIMESTAMP INSPECTION---")
    print(earthquake_df[["id", "time"]].head())
    print(earthquake_df["time"].dtype)


    print("\n--- DATA VALIDATION ---")

    invalid_longitude = earthquake_df[
        (earthquake_df["longitude"] < -180) |
        (earthquake_df["longitude"] > 180)
    ]

    invalid_latitude = earthquake_df[
        (earthquake_df["latitude"] < -90) |
        (earthquake_df["latitude"] > 90)
    ]

    negative_depth = earthquake_df[
        earthquake_df["depth"] < 0
    ]

    print("Negative depth records:", len(negative_depth))

    earthquake_df["negative_depth_flag"] = (
        earthquake_df["depth"] < 0
    )
    invalid_magnitude = earthquake_df[
        (earthquake_df["magnitude"] < 0) |
        (earthquake_df["magnitude"] > 10)
    ]

    print("Invalid longitude records:", len(invalid_longitude))
    print("Invalid latitude records:", len(invalid_latitude))
    print("Negative depth records:", len(negative_depth))
    print("Out-of-range magnitude records:", len(invalid_magnitude))

    print("\n--- NEGATIVE DEPTH INVESTIGATION ---")

    print(
        negative_depth[
            ["id", "magnitude", "place", "depth", "time"]
        ].to_string(index = False)
    )

    os.makedirs("data/processed", exist_ok=True)

    earthquake_df.to_csv(
        "data/processed/earthquakes.csv",
        index=False
    )

    print("\nCleaned data exported successfully!")

    print("\n--- DATAFRAME INSPECTION ---")

    print(earthquake_df.head())

    print("\nDataFrame dimensions:")
    print(earthquake_df.shape)

    print("\nColumn information:")
    earthquake_df.info()

    print("\n--- DATA QUALITY CHECKS ---")

    print("\nMissing values:")
    print(earthquake_df.isnull().sum())

    print("\nDuplicate records:")
    print(earthquake_df.duplicated(subset=["id"]).sum())

    print("\nData types:")
    print(earthquake_df.dtypes)

    print("\nDataset dimensions:")
    print(earthquake_df.shape)


if __name__ == "__main__":
    main()
