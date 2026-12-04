import exifread


def convert_to_degrees(values):

    degrees = float(values[0])
    minutes = float(values[1])
    seconds = float(values[2])

    return degrees + minutes / 60 + seconds / 3600


def extract_gps(filepath):

    with open(filepath, "rb") as file:
        tags = exifread.process_file(
            file, details=False
        )

    latitude = tags.get("GPS GPSLatitude")
    longitude = tags.get("GPS GPSLongitude")

    lat_ref = tags.get("GPS GPSLatitudeRef")
    lon_ref = tags.get("GPS GPSLongitudeRef")

    if not all([latitude, longitude, lat_ref, lon_ref]):
        return None

    lat = convert_to_degrees(latitude.values)
    lon = convert_to_degrees(longitude.values)

    if str(lat_ref) == "S":
        lat = -lat

    if str(lon_ref) == "W":
        lon = -lon

    return {
        "Latitude": lat,
        "Longitude": lon,
        "Google Maps Link":
            f"https://www.google.com/maps?q={lat},{lon}"
    }


if __name__ == "__main__":

    filepath = input("Enter image file path: ")

    try:
        result = extract_gps(filepath)

        if result is None:
            print("No GPS metadata found")

        else:
            print("\n--- GPS METADATA ---\n")

            for key, value in result.items():
                print(key, ":", value)

    except (OSError, ValueError, IndexError) as error:
        print("Error:", error)
        