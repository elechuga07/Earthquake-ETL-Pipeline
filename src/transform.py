import pandas

def transform_earthquake_data(earthquakes):
    transformed_data = []

    for entry in earthquakes:
        earthquake_id = entry["id"]
        properties = entry["properties"]
        geometry = entry["geometry"]
        coordinates = geometry["coordinates"]
        magnitude = properties["mag"]
        place = properties["place"]
        earthquake_time = properties["time"]

        longitude = coordinates[0]
        latitude = coordinates[1]
        depth = coordinates [2]

        earthquake_record = {
            "id": earthquake_id,
            "magnitude": magnitude,
            "place": place,
            "longitude": longitude,
            "latitude": latitude,
            "depth": depth,
            "time": earthquake_time
        }

        transformed_data.append(earthquake_record)

    return transformed_data