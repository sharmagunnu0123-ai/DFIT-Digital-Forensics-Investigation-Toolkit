import psutil
from datetime import datetime


def collect_processes():

    processes = []

    for process in psutil.process_iter():

        try:

            info = {
                "PID": process.pid,
                "Process Name": process.name(),
                "Status": process.status(),

                "Memory (MB)": round(
                    process.memory_info().rss / (1024 * 1024), 2
                ),

                "Executable Path": process.exe(),

                "Creation Time": datetime.fromtimestamp(
                    process.create_time()
                ).strftime("%d-%m-%Y %H:%M:%S")
            }

            processes.append(info)

        except (
            psutil.NoSuchProcess,
            psutil.AccessDenied,
            psutil.ZombieProcess
        ):
            continue

    return processes

def analyze_memory():
    return collect_processes()
if __name__ == "__main__":

    processes = collect_processes()

    print("\n--- MEMORY TRIAGE ANALYSIS ---\n")

    print("Processes Collected:", len(processes))

    for process in processes:

        print("\n------------------------------")

        for key, value in process.items():
            print(key, ":", value)