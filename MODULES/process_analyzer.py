from MODULES.memory_analyzer import collect_processes


def analyze_processes():

    processes = collect_processes()

    flagged_processes = []

    for process in processes:

        path = process["Executable Path"].lower()
        memory = process["Memory (MB)"]

        reasons = []

        if "\\temp\\" in path:
            reasons.append("Running from Temp folder")

        if "\\downloads\\" in path:
            reasons.append("Running from Downloads")

        if memory > 500:
            reasons.append("High memory usage")

        if not path:
            reasons.append("Executable path unavailable")

        if reasons:

            flagged_processes.append({
                "PID": process["PID"],
                "Process Name": process["Process Name"],
                "Memory (MB)": memory,
                "Executable Path": process["Executable Path"],
                "Reasons": reasons
            })

    return {
        "Total Processes": len(processes),
        "Flagged Processes": flagged_processes
    }


if __name__ == "__main__":

    result = analyze_processes()

    print("\n--- PROCESS SECURITY ANALYSIS ---\n")

    print("Total Processes:",
          result["Total Processes"])

    print("Flagged Processes:",
          len(result["Flagged Processes"]))

    for process in result["Flagged Processes"]:

        print("\n-----------------------------")

        for key, value in process.items():
            print(key, ":", value)

    if not result["Flagged Processes"]:
        print("No processes matched the detection rules")