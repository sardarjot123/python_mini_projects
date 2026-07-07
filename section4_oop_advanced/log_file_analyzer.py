import re
from collections import defaultdict

LOG_PATTERN = re.compile(
    r'(?P<ip>\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}).*?\[(?P<timestamp>[^\]]+)\].*?"\s(?P<status>\d{3})\s'
)

def read_lines(file_path):
    try:
        with open(file_path, "r") as f:
            for line in f:
                yield line.strip()
    except FileNotFoundError:
        print(f"File not found: {file_path}")
        return


def parse_logs(file_path):
    ip_counts = defaultdict(int)
    status_counts = defaultdict(int)
    timestamps = []
    total_lines = 0
    matched_lines = 0

    for line in read_lines(file_path):
        total_lines += 1
        match = LOG_PATTERN.search(line)
        if match:
            matched_lines += 1
            ip = match.group("ip")
            status = match.group("status")
            timestamp = match.group("timestamp")

            ip_counts[ip] += 1
            status_counts[status] += 1
            timestamps.append(timestamp)

    return {
        "total_lines": total_lines,
        "matched_lines": matched_lines,
        "ip_counts": ip_counts,
        "status_counts": status_counts,
        "timestamps": timestamps,
    }


def generate_report(data, output_file):
    try:
        with open(output_file, "w") as f:
            f.write("Log File Analysis Report\n")
            f.write("=========================\n\n")
            f.write(f"Total lines processed: {data['total_lines']}\n")
            f.write(f"Matched log entries: {data['matched_lines']}\n\n")

            f.write("Status Code Summary:\n")
            f.write("---------------------\n")
            for status, count in sorted(data["status_counts"].items()):
                f.write(f"{status}: {count}\n")

            f.write("\nTop IP Addresses:\n")
            f.write("-----------------\n")
            sorted_ips = sorted(data["ip_counts"].items(), key=lambda x: x[1], reverse=True)
            for ip, count in sorted_ips[:10]:
                f.write(f"{ip}: {count}\n")

            f.write("\nFirst and Last Timestamps:\n")
            f.write("--------------------------\n")
            if data["timestamps"]:
                f.write(f"First: {data['timestamps'][0]}\n")
                f.write(f"Last: {data['timestamps'][-1]}\n")
            else:
                f.write("No timestamps found\n")

        print(f"Report saved to {output_file}")

    except Exception as e:
        print(f"Error writing report: {e}")


def main():
    input_file = input("Enter log file path: ").strip()
    output_file = "log_report.txt"

    data = parse_logs(input_file)
    generate_report(data, output_file)


if __name__ == "__main__":
    main()