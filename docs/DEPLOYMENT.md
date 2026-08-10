# Deployment & Configuration Guide

## 1. Quick Start with Docker (Backend Server)

```bash
cd server
cp .env.example .env
docker-compose up -d --build
```

The server will start listening on `http://localhost:8000`.

---

## 2. Desktop Agent Setup

```bash
cd desktop
python -m venv venv
# On Windows:
.\venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate

pip install -e .
cp config.yaml.example config.yaml
agent-companion run
```

---

## 3. Android Companion App Setup

1. Open `android/` directory in Android Studio.
2. Ensure JDK 17+ and Android SDK 34+ are configured.
3. Configure target backend URL in `app/src/main/java/com/agentcompanion/app/data/remote/ApiService.kt` or Settings screen.
4. Build and install APK on device:
   ```bash
   ./gradlew assembleDebug
   adb install -r app/build/outputs/apk/debug/app-debug.apk
   ```
5. On phone startup:
   - Grant Notification permission.
   - Grant Battery Optimization Exemption so service stays alive.
   - Enable Overlay permission (`SYSTEM_ALERT_WINDOW`) for full-screen lockscreen alerts.
