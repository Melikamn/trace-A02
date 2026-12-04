import sys
import re
from pathlib import Path


def find_log_files(logs_dir):
    """Find all files whose names end exactly with .log."""
    root = Path(logs_dir)

    if not root.is_dir():
        return []

    return [path for path in root.rglob("*") if path.is_file() and path.name.endswith(".log")]


def valid_time(timestamp):
    """Check hour, minute and second ranges."""
    parts = timestamp.split()

    if len(parts) < 2:
        return None

    match = re.fullmatch(r"(\d{1,2}):(\d{2}):(\d{2})", parts[-1])

    if not match:
        return None

    hour, minute, second = map(int, match.groups())

    if not (0 <= hour <= 23 and 0 <= minute <= 59 and 0 <= second <= 59):
        return None

    return hour


def parse_line(line):
    """Return five valid fields and hour, or None for malformed lines."""
    if not line.strip():
        return None

    fields = [field.strip() for field in line.split("|")]

    if len(fields) != 5 or any(not field for field in fields):
        return None

    hour = valid_time(fields[0])

    if hour is None:
        return None

    status = fields[3]

    if len(status) != 3 or not status.isdecimal():
        return None

    try:
        status_code = int(status)
    except ValueError:
        return None

    return fields, hour, status_code


def collect_stats(log_files):
    """Analyze valid and malformed lines across all log files."""
    stats = {
        "files": len(log_files),
        "errors_5xx": 0,
        "ips": {},
        "hours": {},
        "broken": 0,
        "broken_files": set(),
    }

    for path in log_files:
        try:
            with path.open(encoding="utf-8") as file:
                has_broken_line = False

                for line in file:
                    if not line.strip():
                        continue

                    parsed = parse_line(line)

                    if parsed is None:
                        stats["broken"] += 1
                        has_broken_line = True
                        continue

                    fields, hour, status = parsed
                    ip = fields[1]

                    stats["ips"][ip] = stats["ips"].get(ip, 0) + 1
                    stats["hours"][hour] = stats["hours"].get(hour, 0) + 1

                    if 500 <= status <= 599:
                        stats["errors_5xx"] += 1

                if has_broken_line:
                    stats["broken_files"].add(path.name)

        except (OSError, UnicodeError) as error:
            print(f"Warning: cannot read {path}: {error}", file=sys.stderr)

    return stats


def top_ips(ip_counts, k=3):
    """Return the three most frequent IPs."""
    return sorted(
        ip_counts.items(),
        key=lambda item: (-item[1], item[0])
    )[:k]


def busiest_hour(hour_counts):
    """Return busiest hour; smaller hour wins ties."""
    if not hour_counts:
        return 0

    return min(
        hour_counts,
        key=lambda hour: (-hour_counts[hour], hour)
    )


def format_report(stats):
    """Format results exactly as required by README."""
    ips = top_ips(stats["ips"])

    while len(ips) < 3:
        ips.append(("", 0))

    ip_text = ", ".join(
        f"{ip}={count}" for ip, count in ips
    )

    files_text = ", ".join(sorted(stats["broken_files"]))

    return "\n".join([
        f"files: {stats['files']}",
        f"errors_5xx: {stats['errors_5xx']}",
        f"top_ips: {ip_text}",
        f"busiest_hour: {busiest_hour(stats['hours'])}",
        f"broken: {stats['broken']}",
        f"broken_files: {files_text}",
    ])


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 audit.py <logs_folder>", file=sys.stderr)
        return 1

    logs_dir = sys.argv[1]

    if not Path(logs_dir).is_dir():
        print("Error: logs directory does not exist.", file=sys.stderr)
        return 1

    log_files = find_log_files(logs_dir)
    stats = collect_stats(log_files)

    print(format_report(stats))
    return 0


if __name__ == "__main__":
    sys.exit(main())
