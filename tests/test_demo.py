"""Also executed against the installed wheel outside the source tree."""
import json
import os
from pathlib import Path
import socket
import subprocess
import sys
import tempfile
import time
import unittest
import urllib.request


class DemoTests(unittest.TestCase):
    def test_demo_without_config_preserves_live_state(self):
        with tempfile.TemporaryDirectory() as home:
            state = Path(home) / ".local/share/codex-vpn/widget-snapshot.json"
            state.parent.mkdir(parents=True)
            state.write_text('{"target":"private-sentinel"}')
            with socket.socket() as sock:
                sock.bind(("127.0.0.1", 0))
                port = sock.getsockname()[1]
            base = f"http://127.0.0.1:{port}"
            opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
            proc = subprocess.Popen(
                [sys.executable, "-m", "codex_vpn", "demo", "--port", str(port)],
                env=dict(os.environ, HOME=home, USERPROFILE=home),
            )
            try:
                for _ in range(60):
                    if proc.poll() is not None:
                        self.fail("Demo exited before serving")
                    try:
                        with opener.open(base, timeout=2) as response:
                            self.assertIn(b"OFFLINE DEMO", response.read())
                        break
                    except OSError:
                        time.sleep(0.1)
                else:
                    self.fail("Demo startup timed out")
                with opener.open(base + "/api/status", timeout=2) as response:
                    data = json.load(response)
                self.assertTrue(data["demo"])
                self.assertEqual(data["target"], "203.0.113.10")
                self.assertEqual([d["status"] for d in data["devices"]],
                                 ["ok", "mismatch", "stale"])
                self.assertEqual(state.read_text(), '{"target":"private-sentinel"}')
                self.assertFalse((Path(home) / ".config/codex-vpn").exists())
            finally:
                proc.terminate()
                proc.wait(timeout=5)


if __name__ == "__main__":
    unittest.main()
