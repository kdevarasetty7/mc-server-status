<div align="center">

# ⛏️ Minecraft Server Status Tool, made by linga676767 - kdevarasetty7

**Check any Java Edition server from your terminal, your code or your browser.**

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Edition](https://img.shields.io/badge/Minecraft-Java%20Edition-green)

</div>

---

## 📖 Contents
- [Features](#-features)
- [Quick start](#-quick-start)
- [Command line](#-command-line)
- [Web dashboard](#-web-dashboard)
- [REST API](#-rest-api)
- [TPS setup](#-tps-setup-optional)
- [Configuration](#️-configuration)
- [How it works](#-how-it-works)
- [Troubleshooting](#-troubleshooting)
- [Roadmap](#️-roadmap)

## ✨ Features

| Feature | CLI | Dashboard / API |
|---|:---:|:---:|
| Online or offline | ✅ | ✅ |
| MOTD | ✅ | ✅ |
| Player count and sample of names | ✅ | ✅ |
| Version and ping | ✅ | ✅ |
| TPS (Paper/Spigot with RCON) | ❌ | ✅ |

## 🚀 Quick start

You need **Python 3.10 or newer**. Run these inside the project folder.

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python cli.py play.example.com
```

Replace `play.example.com` with a real server address.

## 💻 Command line

```bash
python cli.py <host[:port]>
```

Example output (illustrative):

```json
{
  "online": true,
  "motd": "A Minecraft Server",
  "players": 2,
  "max_players": 20,
  "names": ["Steve", "Alex"],
  "version": "Paper 1.21.4",
  "ping_ms": 42,
  "tps": null
}
```

## 🌐 Web dashboard

**macOS / Linux**
```bash
export MC_SERVER=play.example.com
python web.py
```

**Windows PowerShell**
```powershell
$env:MC_SERVER="play.example.com"
python web.py
```

Open <http://127.0.0.1:5000>. The page refreshes every 15 seconds and follows your light or dark theme.

## 🔌 REST API

`GET /api/status` returns the status of the server set in `MC_SERVER`.

```bash
curl http://127.0.0.1:5000/api/status
```

| Field | Type | Meaning |
|---|---|---|
| `online` | boolean | Whether the status ping succeeded |
| `motd` | string | Message of the day, without formatting |
| `players` | number | Players online |
| `max_players` | number | Player limit |
| `names` | string[] | Names the server shares (may be partial or empty) |
| `version` | string | Version text reported by the server |
| `ping_ms` | number | Latency in milliseconds |
| `tps` | number or null | 1-minute ticks per second |
| `error` | string | Only present when offline |

When offline, the response holds just `online` and `error`, still with HTTP 200.

## 📈 TPS setup (optional)

TPS is **not** part of the status protocol, so it is read over RCON. This only works on a Paper or Spigot server you control.

1. In `server.properties`, set:
   ```properties
   enable-rcon=true
   rcon.password=choose-a-long-password
   rcon.port=25575
   ```
2. Restart the server.
3. Set `RCON_PASSWORD` in the same terminal, then start `web.py`.

A healthy server runs at about **20 TPS**.

> ⚠️ **Security:** RCON grants console access and is unencrypted. Never expose its port to the internet.

## ⚙️ Configuration

| Variable | Default | Purpose |
|---|---|---|
| `MC_SERVER` | `localhost` | Server shown by the dashboard and API |
| `RCON_PASSWORD` | unset | Turns on TPS lookup |
| `RCON_PORT` | `25575` | RCON port |

RCON connects to the same host as the Minecraft server. These are read from your environment; `.env` files are not loaded.

## 🧠 How it works

```
cli.py ───────────────┐
                      ├──► core.py ──► status ping (mcstatus)
index.html ──► web.py ┘            └─► RCON "tps" (dashboard/API only)
```

```
.
├── core.py            # status and TPS logic
├── cli.py             # command-line entry point
├── web.py             # Flask server and API
├── index.html         # dashboard
├── test_app.py        # tests
└── requirements.txt
```

## 🔧 Troubleshooting

| Problem | Things to check |
|---|---|
| Offline but the server is up | Address, port, firewall, and `enable-status=true` |
| TPS unavailable | RCON enabled, password and port correct, server is Paper/Spigot |
| No player names | The server may hide them or share only some |
| `ModuleNotFoundError` | Activate the virtual environment and reinstall requirements |
| Port 5000 in use | Change `port=5000` in `web.py` |

## 🧪 Tests

```bash
python -m unittest
```

The dashboard and API reuse each result for 10 seconds.

## 🗺️ Roadmap
- [ ] Player count history graph
- [ ] Multiple servers
- [ ] Bedrock Edition support
- [ ] Discord alerts
