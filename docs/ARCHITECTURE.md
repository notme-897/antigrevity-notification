# Agent Companion - Architecture Documentation

## Overview

Agent Companion is an open-source, production-grade bridge between desktop AI coding agents (Google Antigravity, Claude Code, Cursor, Aider, etc.) and an Android mobile device. When a desktop agent finishes a task, requests user permission, encounters an error, or is waiting for input, Agent Companion fires an unmissable alert on the user's Android phone.

---

## High-Level System Architecture

```
┌─────────────────────────────────────────────────────────────────────────┐
│                              DESKTOP AGENT                              │
│                                                                         │
│  ┌──────────────────┐  ┌──────────────────────┐  ┌───────────────────┐  │
│  │AntigravityPlugin │  │   ClaudeCodePlugin   │  │   CursorPlugin    │  │
│  └────────┬─────────┘  └──────────┬───────────┘  └─────────┬─────────┘  │
│           │                       │                        │            │
│           └───────────────────┐   │   ┌────────────────────┘            │
│                               ▼   ▼   ▼                                 │
│                     ┌───────────────────────────┐                       │
│                     │       Plugin Manager      │                       │
│                     └─────────────┬─────────────┘                       │
│                                   │                                     │
│                                   ▼                                     │
│                     ┌───────────────────────────┐                       │
│                     │  Event Dispatcher & Queue │                       │
│                     └─────────────┬─────────────┘                       │
└───────────────────────────────────┼─────────────────────────────────────┘
                                    │ HTTPS POST / WebSocket (JWT Auth)
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                           NOTIFICATION SERVER                           │
│                                                                         │
│                     ┌───────────────────────────┐                       │
│                     │    FastAPI Gateway & Auth │                       │
│                     └─────────────┬─────────────┘                       │
│                                   │                                     │
│                     ┌─────────────▼─────────────┐                       │
│                     │ Deduplication & Queue Engine│                     │
│                     └─────────────┬─────────────┘                       │
│                                   │                                     │
│         ┌─────────────────────────┼─────────────────────────┐           │
│         ▼                         ▼                         ▼           │
│  ┌──────────────┐         ┌──────────────┐         ┌────────────────┐   │
│  │WebSocket Hub │         │ ntfy Gateway │         │   FCM Gateway  │   │
│  └──────┬───────┘         └──────┬───────┘         └────────┬───────┘   │
└─────────┼────────────────────────┼──────────────────────────┼───────────┘
          │ WebSocket Stream       │ WebPush / UnifiedPush    │ FCM Push
          └────────────────────────┼──────────────────────────┘
                                   ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                           ANDROID COMPANION APP                         │
│                                                                         │
│                     ┌───────────────────────────┐                       │
│                     │  AgentCompanionService    │ (Foreground Service)  │
│                     └─────────────┬─────────────┘                       │
│                                   │                                     │
│         ┌─────────────────────────┼─────────────────────────┐           │
│         ▼                         ▼                         ▼           │
│  ┌──────────────┐         ┌──────────────┐         ┌────────────────┐   │
│  │Full Screen   │         │ Alarm Sound  │         │ Continuous     │   │
│  │Alert Activity│         │ Manager      │         │ Vibrator       │   │
│  └──────────────┘         └──────────────┘         └────────────────┘   │
│                                   │                                     │
│                                   ▼                                     │
│                     ┌───────────────────────────┐                       │
│                     │    Room Database & UI     │                       │
│                     └───────────────────────────┘                       │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Design Principles

1. **SOLID Architecture**:
   - **Single Responsibility**: Plugins detect events; Dispatcher transmits; Server queues/routes; Android app alerts user.
   - **Open/Closed**: New AI agent plugins can be added by sub-classing `BaseAgentPlugin` without changing core dispatcher code.
   - **Liskov Substitution**: All plugins strictly adhere to `BaseAgentPlugin` interface.
   - **Interface Segregation**: Clean separation between REST, WebSockets, and Push Adapters.
   - **Dependency Injection**: Utilized in FastAPI (Depends) and Android app (Hilt).

2. **Reliability & Resilience**:
   - Deduplication engine uses SHA-256 hash windows to prevent alert fatigue from repeated logs.
   - Retries with exponential backoff on network failures.
   - Android app uses a Foreground Service with ONGOING notifications and `AlarmManager` loops.

3. **Security**:
   - OAuth2 / JWT authentication for all HTTP and WebSocket connections.
   - Optional payload encryption (AES-256-GCM) for sensitive event data across untrusted networks.
