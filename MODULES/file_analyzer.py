import os
import filetype


def analyze_file(filepath):

    extension = os.path.splitext(filepath)[1]
    extension = extension.lower().lstrip(".")

    with open(filepath, "rb") as file:
        signature = file.read(16).hex(" ").upper()

    kind = filetype.guess(filepath)

    result = {
        "File Name": os.path.basename(filepath),
        "File Extension": extension,
        "Magic Bytes": signature
    }

    if kind is None:

        result["Actual File Type"] = "Unknown"
        result["MIME Type"] = "Unknown"
        result["Status"] = "Unable to Verify"

    else:

        result["Actual File Type"] = kind.extension
        result["MIME Type"] = kind.mime

        actual = kind.extension

        if extension == actual or (
            actual == "jpg" and extension == "jpeg"
        ):
            result["Status"] = "Extension Matches"

        else:
            result["Status"] = "Extension Mismatch"

    return result


if __name__ == "__main__":

    filepath = input("Enter evidence file path: ")

    try:
        result = analyze_file(filepath)

        print("\n--- FILE SIGNATURE ANALYSIS ---\n")

        for key, value in result.items():
            print(key, ":", value)

    except (OSError, ValueError) as error:
        print("Error:", error)