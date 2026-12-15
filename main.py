from datetime import date, timedelta
from src.extract import extract_earthquake_data

def main():

    
    end_date = date.today()
    start_date = end_date - timedelta(days = 7) #retrieving from last 7 days

    print("Starting earthquake data extraction...")

    print(f"Date range: {start_date} to {end_date}")

    earthquakes = extract_earthquake_data(start_date, end_date)

    if earthquakes:
        print("\n---DATA INSPECTION---")

        print("Record keys:") 
        print(earthquakes[0].keys())

        print("\nProperties:")
        print(earthquakes[0]["properties"].keys())

        print("\nGeometry:")
        print(earthquakes[0]["geometry"])

    print(f"Extraction successful!")

    print(f"Total records retrieved: {len(earthquakes)}")

    if earthquakes:
        print("First earthquake record:")
        print(earthquakes[0])
    else:
        print("No earthquake records found.")

if __name__ == "__main__":
        main()