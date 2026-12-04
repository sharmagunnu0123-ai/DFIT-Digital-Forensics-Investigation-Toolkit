import re
from MODULES.hash_checker import calculate_hashes

def verify_integrity(filepath, original_hash):

    original_hash = original_hash.strip().lower()

    if not re.fullmatch(r"[0-9a-f]{64}", original_hash):
        raise ValueError("Invalid SHA-256 hash")

    hashes = calculate_hashes(filepath)

    current_hash = hashes["SHA256"]

    return {
        "Original Hash": original_hash,
        "Current Hash": current_hash,
        "Match": original_hash == current_hash
    }


if __name__ == "__main__":

    filepath = input("Enter evidence file path: ")
    original_hash = input("Enter original SHA-256 hash: ")

    try:
        result = verify_integrity(filepath, original_hash)

        print("\nOriginal Hash:", result["Original Hash"])
        print("Current Hash:", result["Current Hash"])

        if result["Match"]:
            print("Integrity Verified: Hashes Match")
        else:
            print("Integrity Failed: Hash Mismatch")

    except (OSError, ValueError) as error:
        print("Error:", error)