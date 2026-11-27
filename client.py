"""Interactive TCP client for the local echo server."""

import argparse
from datetime import datetime
import socket

HOST = "127.0.0.1"
DEFAULT_PORT = 5050


def log(message: str) -> None:
    print(f"[{datetime.now().astimezone().isoformat(timespec='seconds')}] {message}", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Localhost TCP message client")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    parser.add_argument("--message", help="One message to send, followed by quit (for repeatable tests)")
    args = parser.parse_args()
    if not 1 <= args.port <= 65535:
        parser.error("port must be between 1 and 65535")

    try:
        # A timeout prevents an inactive server from hanging the client.
        with socket.create_connection((HOST, args.port), timeout=5) as connection:
            connection.settimeout(10)
            log(f"Connected to server at {HOST}:{args.port}")
            with connection.makefile("r", encoding="utf-8") as reader:
                if args.message is None:
                    print("Enter messages; type 'quit' for graceful disconnection.", flush=True)
                messages = [args.message, "quit"] if args.message is not None else None
                while True:
                    if messages is not None:
                        if not messages:
                            break
                        message = messages.pop(0)
                    else:
                        try:
                            message = input("Message: ")
                        except EOFError:
                            message = "quit"
                    connection.sendall((message + "\n").encode("utf-8"))
                    log(f"Sent to server: {message}")
                    response = reader.readline()
                    if not response:
                        log("Server disconnected without a response")
                        break
                    log(f"Received from server: {response.rstrip()}")
                    if message.lower() == "quit":
                        log("Clean disconnection completed")
                        break
    except ConnectionRefusedError:
        log(f"Connection refused: no server is listening at {HOST}:{args.port}")
        raise SystemExit(1) from None
    except (socket.timeout, TimeoutError):
        log("Connection timed out; check that the server is available")
        raise SystemExit(1) from None
    except OSError as exc:
        log(f"Client networking error: {exc}")
        raise SystemExit(1) from exc
    except KeyboardInterrupt:
        log("Client interrupted; socket closed")


if __name__ == "__main__":
    main()
