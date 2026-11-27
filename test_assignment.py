"""Repeatable localhost integration tests; remote host is never contacted."""
import pathlib
import socket
import subprocess
import sys
import time
import unittest
from unittest.mock import patch

ROOT = pathlib.Path(__file__).parent
PYTHON = sys.executable


def free_port():
    with socket.socket() as probe:
        probe.bind(('127.0.0.1', 0))
        return probe.getsockname()[1]


class AssignmentTests(unittest.TestCase):
    def test_successful_exchange_and_clean_shutdown(self):
        port = free_port()
        server = subprocess.Popen([PYTHON, '-u', str(ROOT / 'server.py'), '--port', str(port)], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        try:
            for _ in range(40):
                if server.poll() is not None:
                    self.fail('server unexpectedly exited')
                try:
                    with socket.create_connection(('127.0.0.1', port), timeout=.1):
                        break
                except OSError:
                    time.sleep(.05)
            else:
                self.fail('server failed to start')
            client = subprocess.run([PYTHON, str(ROOT / 'client.py'), '--port', str(port), '--message', 'Hello from client'], capture_output=True, text=True, timeout=10)
            self.assertEqual(client.returncode, 0, client.stderr)
            self.assertIn('Server received: Hello from client', client.stdout)
            self.assertIn('Clean disconnection completed', client.stdout)
        finally:
            server.terminate()
            server.communicate(timeout=5)

    def test_connection_refused(self):
        port = free_port()
        result = subprocess.run([PYTHON, str(ROOT / 'client.py'), '--port', str(port), '--message', 'Hello'], capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('Connection refused', result.stdout)

    def test_invalid_port_and_unauthorized_host(self):
        for args in (['--range', '0', '80'], ['--ports', '65536'], ['--ports', '80', '--host', 'example.com']):
            with self.subTest(args=args):
                result = subprocess.run([PYTHON, str(ROOT / 'port_scanner.py'), *args], capture_output=True, text=True)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn('error:', result.stderr)

    def test_scanner_open_and_closed_ports(self):
        with socket.socket() as listener:
            listener.bind(('127.0.0.1', 0))
            listener.listen(1)
            open_port = listener.getsockname()[1]
            closed_port = free_port()
            result = subprocess.run([PYTHON, str(ROOT / 'port_scanner.py'), '--ports', str(open_port), str(closed_port), '--delay', '.1'], capture_output=True, text=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn(f'TCP port {open_port}: OPEN', result.stdout)
            self.assertIn(f'TCP port {closed_port}: CLOSED', result.stdout)

    def test_unreachable_host_dns_error_simulated(self):
        # No external network access: simulate DNS failure on an authorized hostname.
        import port_scanner
        with patch('socket.gethostbyname', side_effect=socket.gaierror('simulated DNS failure')):
            with patch('sys.argv', ['port_scanner.py', '--host', 'scanme.nmap.org', '--ports', '22']):
                with self.assertRaises(SystemExit) as caught:
                    port_scanner.main()
                self.assertEqual(caught.exception.code, 1)


if __name__ == '__main__':
    unittest.main(verbosity=2)
