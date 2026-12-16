import unittest
from unittest.mock import patch

import web
from core import get_status, parse_tps


class Tests(unittest.TestCase):
    def test_parse_tps(self):
        self.assertEqual(parse_tps("§6TPS from last 1m, 5m, 15m: §a19.8, §a20.0, §a20.0"), 19.8)
        self.assertIsNone(parse_tps("Unknown command"))

    def test_offline_server(self):
        self.assertFalse(get_status("127.0.0.1:1")["online"])

    def test_api_caches(self):
        web.cache["data"] = None
        with patch("web.get_status", return_value={"online": True}) as fake:
            client = web.app.test_client()
            client.get("/api/status")
            client.get("/api/status")
        self.assertEqual(fake.call_count, 1)


if __name__ == "__main__":
    unittest.main()
