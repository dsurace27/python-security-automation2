"""Low-rate TCP connect scanner restricted to the two assignment targets."""

import argparse
from datetime import datetime
import errno
import socket
import time

ALLOWED_TARGETS = {"127.0.0.1", "localhost", "scanme.nmap.org"}
# Avoid broad or aggressive remote scanning; keep the sample range small.
MAX_REMOTE_PORTS = 10


def log(message: str) -> None:
    print(f"[{datetime.now().astimezone().isoformat(timespec='seconds')}] {message}", flush=True)


def port_number(value: str) -> int:
    try:
        port = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("port must be an integer") from exc
    if not 1 <= port <= 65535:
        raise argparse.ArgumentTypeError("port must be between 1 and 65535")
    return port


def main() -> None:
    parser = argparse.ArgumentParser(description="Authorized low-rate TCP port scanner")
    parser.add_argument("--host", default="127.0.0.1", help="127.0.0.1, localhost, or scanme.nmap.org")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--ports", nargs="+", type=port_number, help="Individual ports (example: 80 443 22 21)")
    group.add_argument("--range", nargs=2, type=port_number, metavar=("START", "END"), help="Inclusive port range")
    parser.add_argument("--timeout", type=float, default=1.0, help="Timeout per port in seconds")
    parser.add_argument("--delay", type=float, default=0.2, help="Delay between connection attempts")
    args = parser.parse_args()

    if args.host not in ALLOWED_TARGETS:
        parser.error("host is not authorized; use localhost, 127.0.0.1, or scanme.nmap.org")
    if not 0.1 <= args.timeout <= 10:
        parser.error("timeout must be from 0.1 to 10 seconds")
    if not 0.1 <= args.delay <= 5:
        parser.error("delay must be from 0.1 to 5 seconds")
    if args.range:
        start, end = args.range
        if start > end:
            parser.error("range START must be less than or equal to END")
        ports = list(range(start, end + 1))
    else:
        ports = list(dict.fromkeys(args.ports))  # Deduplicate without changing order.
    if args.host == "scanme.nmap.org" and len(ports) > MAX_REMOTE_PORTS:
        parser.error("scanme.nmap.org scans are limited to 10 ports per run")

    try:
        # DNS may fail even for a correctly typed host name.
        address = socket.gethostbyname(args.host)
    except socket.gaierror as exc:
        log(f"Host could not be resolved: {exc}")
        raise SystemExit(1) from None

    log(f"Starting scan of {args.host} ({address}); ports: {len(ports)}")
    start_time = time.perf_counter()
    open_count = 0
    closed_count = 0
    filtered_count = 0
    for index, port in enumerate(ports):
        # Every connection attempt is closed, including unsuccessful ones.
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as connection:
                connection.settimeout(args.timeout)
                status = connection.connect_ex((address, port))
            if status == 0:
                result = "OPEN"
                open_count += 1
            elif status in (errno.ECONNREFUSED, 10061):
                result = "CLOSED (connection refused)"
                closed_count += 1
            else:
                result = f"UNREACHABLE/FILTERED (socket code {status})"
                filtered_count += 1
        except OSError as exc:
            result = f"ERROR ({exc})"
            filtered_count += 1
        log(f"TCP port {port}: {result}")
        if index < len(ports) - 1:
            time.sleep(args.delay)
    elapsed = time.perf_counter() - start_time
    log(f"Finished: {open_count} open, {closed_count} closed, {filtered_count} filtered/error; {elapsed:.2f} seconds")


if __name__ == "__main__":
    main()
