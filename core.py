import os
import re
import socket
import struct

from mcstatus import JavaServer


def _read(sock, n):
    data = b""
    while len(data) < n:
        chunk = sock.recv(n - len(data))
        if not chunk:
            raise ConnectionError("RCON connection closed")
        data += chunk
    return data


def _packet(sock, kind, body):
    payload = struct.pack("<ii", 1, kind) + body.encode() + b"\0\0"
    sock.sendall(struct.pack("<i", len(payload)) + payload)
    size = struct.unpack("<i", _read(sock, 4))[0]
    reply = _read(sock, size)
    return struct.unpack("<i", reply[:4])[0], reply[8:-2].decode(errors="replace")


def parse_tps(text):
    text = re.sub("§.", "", text)
    if "TPS" not in text or ":" not in text:
        return None
    values = re.findall(r"\d+(?:\.\d+)?", text.split(":", 1)[1])
    return float(values[0]) if values else None


def get_tps(host):
    """1-minute TPS via RCON (Paper/Spigot). None if not configured or unavailable."""
    password = os.getenv("RCON_PASSWORD")
    if not password:
        return None
    try:
        with socket.create_connection((host, int(os.getenv("RCON_PORT", "25575"))), timeout=3) as s:
            if _packet(s, 3, password)[0] == -1:
                return None
            return parse_tps(_packet(s, 2, "tps")[1])
    except (OSError, struct.error):
        return None


def get_status(address, with_tps=False):
    try:
        server = JavaServer.lookup(address, timeout=3)
        s = server.status()
    except Exception as error:
        return {"online": False, "error": str(error) or type(error).__name__}
    return {
        "online": True,
        "motd": s.motd.to_plain(),
        "players": s.players.online,
        "max_players": s.players.max,
        "names": [p.name for p in s.players.sample or []],
        "version": s.version.name,
        "ping_ms": round(s.latency),
        "tps": get_tps(server.address.host) if with_tps else None,
    }
