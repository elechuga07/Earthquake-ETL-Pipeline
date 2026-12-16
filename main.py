
from datetime import date, timedelta
import pandas as pd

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
