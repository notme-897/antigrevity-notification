# Agent Companion 🚀

> **Never miss an AI Coding Agent prompt again.**

Agent Companion is an open-source, production-grade system that bridges your desktop AI coding agents (**Google Antigravity**, **Claude Code**, **Cursor**, **Aider**, etc.) with your Android mobile device. Whenever your desktop AI agent finishes a task, requests permissions, requires user confirmation, or encounters an error, your Android phone immediately alerts you with an unmissable lock-screen notification, loud audio alarm, continuous vibration, and flash.

---

## Key Features

- **Modular Desktop Agent**: Python-based event dispatcher with an extensible plugin architecture (`BaseAgentPlugin`).
- **FastAPI Notification Backend**: High-performance REST & WebSocket gateway supporting deduplication, message queuing, JWT authentication, and Docker deployment.
- **Unmissable Android Companion App**: Native Kotlin + Jetpack Compose app with Material 3, Room DB, Hilt DI, ongoing Foreground Service, custom audio alarm, continuous vibration, and lockscreen full-screen alerts (`FullScreenAlertActivity`).
- **Extra Features**: Event history, daily statistical tracking (response times, interruption counts, task durations), Quick Settings Tile, Glance Home Screen Widget, and Wear OS readiness.
- **Multi-Agent Support**: Out-of-the-box support for Google Antigravity, Claude Code, Cursor, Aider, and custom log files.

---

## System Architecture

```
[ Desktop AI Agents ] ──> [ Desktop Agent Service ] ──(HTTPS/WS)──> [ Notification Server ] ──(WS/Push)──> [ Android Companion App ]
```

For full architectural blueprints, see [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md).

---

## Directory Structure

```
.
├── docs/                      # Comprehensive Architecture & Protocol Specs
│   ├── ARCHITECTURE.md
│   ├── EVENT_PROTOCOL.md
│   ├── API_SPEC.md
│   └── DEPLOYMENT.md
├── desktop/                   # Desktop Monitoring Service (Python 3.11+)
│   ├── agent_companion/
│   │   ├── plugins/           # Antigravity, Claude Code, Cursor, Generic plugins
│   │   ├── dispatcher.py      # Network dispatcher with deduplication & retries
│   │   └── cli.py             # CLI Entrypoint
│   └── tests/
├── server/                    # Notification Backend (FastAPI + WebSockets + Docker)
│   ├── app/
│   │   ├── api/v1/            # Auth, Events, Stats, WebSocket routes
│   │   ├── services/          # Event & Stats processing logic
│   │   └── transports/        # WebSockets & ntfy.sh push adapters
│   ├── Dockerfile
│   └── docker-compose.yml
├── android/                   # Android Companion App (Kotlin + Jetpack Compose + Material 3)
│   ├── app/src/main/
│   │   ├── java/com/agentcompanion/app/
│   │   │   ├── ui/alert/      # FullScreenAlertActivity (Unmissable alert)
│   │   │   ├── service/       # AgentCompanionService (Foreground Service)
│   │   │   ├── data/          # Room DB & Retrofit WebSockets
│   └── build.gradle.kts
└── .github/workflows/         # CI/CD Workflows for Desktop, Server, and Android
```

---

## Quick Start

### 1. Launch Notification Backend Server

```bash
cd server
docker-compose up -d --build
```

### 2. Run Desktop Monitoring Service

```bash
cd desktop
pip install -e .
cp config.yaml.example config.yaml
agent-companion run
```

### 3. Build & Install Android App

Open `android/` in Android Studio or run:

```bash
cd android
./gradlew assembleDebug
adb install -r app/build/outputs/apk/debug/app-debug.apk
```

---

## License

MIT License. Open source and community driven.
