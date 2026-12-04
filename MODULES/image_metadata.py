from PIL import Image
import exifread


def extract_image_metadata(filepath):

    with Image.open(filepath) as image:

        metadata = {
            "Image Format": image.format,
            "Image Width": image.width,
            "Image Height": image.height,
            "Color Mode": image.mode
        }

    with open(filepath, "rb") as file:
        tags = exifread.process_file(
            file, details=False
        )

    metadata["Camera Brand"] = str(
        tags.get("Image Make", "Not Available")
    )

    metadata["Camera Model"] = str(
        tags.get("Image Model", "Not Available")
    )

    metadata["Date Taken"] = str(
        tags.get("EXIF DateTimeOriginal", "Not Available")
    )

    metadata["Software"] = str(
        tags.get("Image Software", "Not Available")
    )

    metadata["ISO"] = str(
        tags.get("EXIF ISOSpeedRatings", "Not Available")
    )

    metadata["Exposure Time"] = str(
        tags.get("EXIF ExposureTime", "Not Available")
    )

    return metadata


if __name__ == "__main__":

    filepath = input("Enter image file path: ")

    try:
        metadata = extract_image_metadata(filepath)

        print("\n--- IMAGE METADATA ---\n")

        for key, value in metadata.items():
            print(key, ":", value)

    except (OSError, ValueError) as error:
        print("Error:", error)