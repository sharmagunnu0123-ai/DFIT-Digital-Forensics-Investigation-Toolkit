import hashlib


def calculate_hashes(filepath):

    md5 = hashlib.md5()
    sha1 = hashlib.sha1()
    sha256 = hashlib.sha256()

    with open(filepath, "rb") as file:

        while True:

            chunk = file.read(4096)

            if not chunk:
                break

            md5.update(chunk)
            sha1.update(chunk)
            sha256.update(chunk)

    return {
        "MD5": md5.hexdigest(),
        "SHA1": sha1.hexdigest(),
        "SHA256": sha256.hexdigest()
    }


if __name__ == "__main__":

    filepath = input("Enter evidence file path: ")

    try:
        hashes = calculate_hashes(filepath)

        for algorithm, value in hashes.items():
            print(algorithm, ":", value)

    except OSError as error:
        print("Unable to read file:", error)