# Python Socket and Port Scanner Assignment

Python 3.9+ required. No third-party packages required. All socket communication uses TCP.

## Part 1: two terminal windows

**Terminal 1 (server):**

```powershell
python server.py
```

**Terminal 2 (client):**

```powershell
python client.py
```

Type `Hello from client`, press Enter, and then type `quit`. Capture BOTH terminal windows showing the timestamps, request, reply, and clean disconnect. Keep server running while testing the scanner. To demonstrate server shutdown, press Ctrl+C in Terminal 1 and capture the log. Then run `python client.py --message "Connection test"` to capture connection-refused handling. Restart the server for the next section.

For automated demonstration, `python client.py --message "Hello from client"` sends a message and then `quit`.

## Part 2: scanner test commands (PowerShell or CMD)

```powershell
# Server running on port 5000: show that port is open alongside closed common ports.
python port_scanner.py --ports 5000 80 443 22 21

# Custom range, including the server's TCP port.
python port_scanner.py --range 4998 5002

# Another range for performance comparison.
python port_scanner.py --range 4995 5005

# Invalid low/high port values and invalid reversed range.
python port_scanner.py --ports 0
python port_scanner.py --ports 65536
python port_scanner.py --range 5005 4995

# Unauthorized target rejected by design.
python port_scanner.py --host example.com --ports 80
```

The scanner supports only `localhost`, `127.0.0.1`, and `scanme.nmap.org` names, caps remote runs to 10 ports, and pauses at least 0.1 seconds between probes. `CLOSED` and `UNREACHABLE/FILTERED` are distinct results. Port 5000 is open only while the supplied server is listening.

**Required selected remote ports:** The assignment includes `scanme.nmap.org`, but the site's published permission expressly covers **Nmap** scanning rather than arbitrary custom scanners. Ask your instructor or the host operator to confirm authorization for a custom Python scanner before executing this line:

```powershell
python port_scanner.py --host scanme.nmap.org --ports 21 22 80 443 --delay 1
```

Do not target other public systems. Do not run repeated remote probes. To demonstrate unreachable-host handling without contacting a prohibited host, `python test_assignment.py` includes a simulated DNS-resolution failure against the allowed hostname.

## Timestamped screenshots and evidence checklist

1. Server listening on `127.0.0.1:5000` in Terminal 1.
2. Client connected, message sent, response received, and `quit` confirmed in Terminal 2.
3. Server received message, sent reply, and recorded connection closing in Terminal 1.
4. Server stopped with Ctrl+C; client afterward shows `Connection refused`.
5. Local scanner results with TCP port 5000 `OPEN` and at least one `CLOSED` port.
6. Local scanner results for custom ranges 4998–5002 and 4995–5005; compare elapsed time.
7. Invalid port, reversed range, unauthorized host error messages.
8. Simulated unreachable host evidence in unit-test output; if a genuine unreachable-host screenshot is required, ask instructor which authorized hostname and failure setup to use.
9. Selected ports on scanme.nmap.org, only *after* confirming appropriate permission.
10. GitHub repository page showing uploaded scripts and README.

Each program prints date/time and timezone in its output. Use real screenshots from your OWN terminal for submission (Windows: Win+Shift+S). Do not represent example outputs as actual tests.

## Test suite

```powershell
python -m unittest -v test_assignment.py
```

## Upload to GitHub

Create a repository under your account, then from this folder run:

```powershell
git init
git add server.py client.py port_scanner.py test_assignment.py README.md
git commit -m "Add socket communication and authorized port scanner"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

Replace placeholders with your real GitHub repository link. Git and GitHub must be installed/configured. Never upload credentials or screenshots revealing private information.

## Personal reflection guide (WRITE IT YOURSELF, 1–2 pages)

Address these topics with specific, truthful examples **after you run the scripts**:

- Your approach: TCP server `bind`/`listen`/`accept`, client `create_connection`, messages, `quit`, and timeouts.
- Challenges you personally encountered and what you actually changed; avoid claiming unperformed debugging.
- AI disclosure: mention that ChatGPT was asked to implement the three scripts with error handling, comments, localhost tests, and a scanner limited to authorized targets. Include your own actual prompt text and any further prompts you use.
- Explain modifications you made personally after reading/testing the code and the effect of those changes.
- Security: localhost-only message server, timeouts, cleanup, scanner host allowlist, throttling, no exploit testing.
- Legal/ethical: require permission; avoid disruptive probes; discuss the difference between Nmap's documented permission and a Python scanner.
- Learning: connection lifecycle, open vs. closed TCP ports, failures, and automation tradeoffs.

APA 7 reference:

Nmap Project. (n.d.). *Legal issues*. https://nmap.org/book/legal-issues.html

Also useful: Python Software Foundation. (n.d.). *socket — Low-level networking interface*. Python documentation. https://docs.python.org/3/library/socket.html
