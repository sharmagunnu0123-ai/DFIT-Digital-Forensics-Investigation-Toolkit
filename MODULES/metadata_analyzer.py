import os
from datetime import datetime


def extract_metadata(filepath):

    stats = os.stat(filepath)

    metadata = {
        "File Name": os.path.basename(filepath),
        "File Path": os.path.abspath(filepath),
        "File Extension": os.path.splitext(filepath)[1],
        "File Size (Bytes)": stats.st_size,
        "File Size (KB)": round(stats.st_size / 1024, 2),

        "Creation Time": datetime.fromtimestamp(
            stats.st_birthtime
        ).strftime("%d-%m-%Y %H:%M:%S"),

        "Modification Time": datetime.fromtimestamp(
            stats.st_mtime
        ).strftime("%d-%m-%Y %H:%M:%S"),

        "Last Access Time": datetime.fromtimestamp(
            stats.st_atime
        ).strftime("%d-%m-%Y %H:%M:%S")
    }

    return metadata


if __name__ == "__main__":

    filepath = input("Enter evidence file path: ")

    try:
        metadata = extract_metadata(filepath)

        print("\n--- FILE METADATA ---\n")

        for key, value in metadata.items():
            print(key, ":", value)

    except OSError as error:
        print("Error:", error)