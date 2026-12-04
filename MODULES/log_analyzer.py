from collections import Counter


def analyze_logs(filepath):

    total = 0
    successful = 0
    failed = 0
    warnings = 0
    errors = 0

    failed_ips = Counter()
    suspicious_events = []

    with open(filepath, "r", encoding="utf-8") as file:

        for line in file:

            line = line.strip()

            if not line:
                continue

            total += 1

            parts = line.split()
            event = " ".join(parts[2:4])

            if event == "LOGIN SUCCESS":
                successful += 1

            elif event == "LOGIN FAILED":
                failed += 1

                if len(parts) >= 6:
                    ip = parts[5]
                    failed_ips[ip] += 1

                suspicious_events.append(line)

            elif len(parts) >= 3 and parts[2] == "WARNING":
                warnings += 1
                suspicious_events.append(line)

            elif len(parts) >= 3 and parts[2] == "ERROR":
                errors += 1
                suspicious_events.append(line)

    suspicious_ips = {
        ip: count
        for ip, count in failed_ips.items()
        if count >= 3
    }

    return {
        "Total Log Entries": total,
        "Successful Logins": successful,
        "Failed Logins": failed,
        "Warnings": warnings,
        "Errors": errors,
        "Suspicious IPs": suspicious_ips,
        "Suspicious Events": suspicious_events
    }


if __name__ == "__main__":

    filepath = input("Enter log file path: ")

    try:

        result = analyze_logs(filepath)

        print("\n--- SECURITY LOG ANALYSIS ---\n")

        for key, value in result.items():

            if key not in ["Suspicious IPs",
                           "Suspicious Events"]:
                print(key, ":", value)

        print("\n--- SUSPICIOUS IP ADDRESSES ---")

        if result["Suspicious IPs"]:

            for ip, count in result["Suspicious IPs"].items():
                print(ip, ":", count, "failed attempts")

        else:
            print("No repeated failed login IPs found")

        print("\n--- SUSPICIOUS EVENTS ---")

        for event in result["Suspicious Events"]:
            print(event)

    except (OSError, UnicodeError) as error:
        print("Error:", error)