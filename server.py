import argparse
from datetime import datetime
import socket

HOST = "127.0.0.1"
DEFAULT_PORT = 5000


def log(message: str) -> None:
    """Print a timestamp for assignment evidence."""
    print(f"[{datetime.now().astimezone().isoformat(timespec='seconds')}] {message}", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Localhost TCP message server")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    args = parser.parse_args()
    if not 1 <= args.port <= 65535:
        parser.error("port must be between 1 and 65535")

    try:
        # Context managers close both the listening and connected sockets.
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
            server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            server.bind((HOST, args.port))
            server.listen(1)
            log(f"Server listening on {HOST}:{args.port}")
            log("Press Ctrl+C to stop the server")
            while True:
                # The server continues accepting clients until interrupted.
                connection, address = server.accept()
                with connection:
                    connection.settimeout(30)
                    log(f"Client connected: {address[0]}:{address[1]}")
                    # makefile permits newline-delimited messages over TCP.
                    with connection.makefile("r", encoding="utf-8") as reader:
                        while True:
                            try:
                                line = reader.readline()
                            except (socket.timeout, TimeoutError, OSError) as exc:
                                log(f"Connection read error: {exc}")
                                break
                            if not line:
                                log("Client disconnected cleanly (EOF)")
                                break
                            message = line.rstrip("\r\n")
                            log(f"Received from client: {message}")
                            response = "Goodbye! Connection closing." if message.lower() == "quit" else f"Server received: {message}"
                            try:
                                connection.sendall((response + "\n").encode("utf-8"))
                            except OSError as exc:
                                log(f"Connection send error: {exc}")
                                break
                            log(f"Sent response: {response}")
                            if message.lower() == "quit":
                                log("Client requested clean disconnection")
                                break
                    log("Connection closed")
    except KeyboardInterrupt:
        log("Server stopped cleanly by user")
    except OSError as exc:
        log(f"Server error: {exc}")
        raise SystemExit(1) from exc


if __name__ == "__main__":
    main()
