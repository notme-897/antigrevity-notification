# Event Protocol Specification

Version: `1.0.0`

## JSON Event Schema

Every event emitted by a desktop AI agent plugin and sent to the Notification Server follows this standardized JSON structure:

```json
{
  "event_id": "evt_1234567890abcdef",
  "agent": "Antigravity",
  "event_type": "waiting_for_input",
  "title": "Permission Required",
  "message": "Google Antigravity requires user confirmation to execute bash command 'git push'.",
  "severity": "critical",
  "timestamp": "2026-08-06T12:46:56Z",
  "metadata": {
    "workspace": "d:/anigrevity app",
    "conversation_id": "4b0970c2-0e51-42cf-9102-730b445b3503",
    "execution_time_seconds": 45.2,
    "suggested_actions": ["continue", "dismiss", "snooze"]
  }
}
```

## Enumerations

### `agent`
- `Antigravity`
- `ClaudeCode`
- `Cursor`
- `OpenAICodex`
- `GeminiCLI`
- `GitHubCopilot`
- `Windsurf`
- `ContinueDev`
- `Aider`
- `AnythingLLM`
- `Generic`

### `event_type`
- `task_completed`: Agent has finished processing current user prompt.
- `waiting_for_input`: Agent is waiting for user prompt/response.
- `permission_required`: Agent requires tool execution or file edit permission.
- `error`: Agent encountered an unhandled exception or crash.
- `idle_state`: Agent has been inactive for specified threshold.

### `severity`
- `info`: Silent or passive status update.
- `warning`: Standard notification alert.
- `critical`: High-priority alert triggering Android full-screen override, alarm sound, continuous vibration, and screen flash.
