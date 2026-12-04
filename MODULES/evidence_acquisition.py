import shutil
from pathlib import Path
from datetime import datetime

from MODULES.hash_checker import calculate_hashes


def acquire_evidence(filepath):

    source = Path(filepath)

    if not source.is_file():
        raise FileNotFoundError("Evidence file not found")

    project_folder = Path(__file__).resolve().parent.parent

    evidence_folder = project_folder / "EVIDENCE"

    evidence_folder.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S_%f"
    )

    destination = evidence_folder / (
        timestamp + "_" + source.name
    )

    original_hash = calculate_hashes(source)["SHA256"]

    with source.open("rb") as original:
        with destination.open("xb") as copied:
            shutil.copyfileobj(original, copied)

    copied_hash = calculate_hashes(destination)["SHA256"]

    return {
        "Original File": str(source),
        "Acquired File": str(destination),
        "Acquisition Time": datetime.now().isoformat(),
        "Original SHA256": original_hash,
        "Copied SHA256": copied_hash,
        "Integrity Verified": original_hash == copied_hash
    }


if __name__ == "__main__":

    filepath = input("Enter evidence file path: ")

    try:
        result = acquire_evidence(filepath)

        print("\n--- EVIDENCE ACQUISITION ---\n")

        for key, value in result.items():
            print(key, ":", value)

    except OSError as error:
        print("Error:", error)