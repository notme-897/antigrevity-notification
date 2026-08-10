# REST API & WebSocket Specification

Base URL: `http://localhost:8000/api/v1`

## Authentication

All secured endpoints require HTTP Bearer JWT token header:
`Authorization: Bearer <JWT_TOKEN>`

---

## Endpoints

### 1. Authentication & Pairing
- **POST** `/auth/token`
  - Body: `{"client_id": "desktop_main", "secret": "..."}`
  - Response: `{"access_token": "...", "token_type": "bearer"}`

### 2. Events API
- **POST** `/events`
  - Ingest an event from desktop agent.
  - Body: `EventPayload` (defined in Event Protocol)
  - Response: `{"status": "queued", "event_id": "..."}`

- **GET** `/events`
  - Retrieve historical events.
  - Query Params: `limit=50`, `agent=Antigravity`, `severity=critical`
  - Response: `[EventPayload]`

- **POST** `/events/{event_id}/action`
  - Remote response action from Android app (e.g. continue, dismiss, snooze).
  - Body: `{"action": "continue", "snooze_minutes": 2}`
  - Response: `{"status": "acknowledged"}`

### 3. Statistics API
- **GET** `/stats`
  - Retrieve daily activity, response times, interruption counts, and average task durations.
  - Response:
    ```json
    {
      "total_tasks": 42,
      "total_interruptions": 15,
      "avg_duration_seconds": 128.5,
      "avg_response_time_seconds": 14.2,
      "desktop_online": true
    }
    ```

### 4. Real-Time WebSockets
- **WS** `/ws?token=<JWT_TOKEN>`
  - Persistent WebSocket connection for desktop agents and Android clients.
  - Server pushes new event JSON frames immediately upon ingestion.
