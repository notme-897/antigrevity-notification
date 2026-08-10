package com.agentcompanion.app.service

import android.app.PendingIntent
import android.app.Service
import android.content.Intent
import android.os.IBinder
import androidx.core.app.NotificationCompat
import com.agentcompanion.app.AgentCompanionApp
import com.agentcompanion.app.data.local.AgentDatabase
import com.agentcompanion.app.data.local.EventEntity
import com.agentcompanion.app.data.remote.WebSocketClient
import com.agentcompanion.app.ui.alert.FullScreenAlertActivity
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch

class AgentCompanionService : Service() {

    private lateinit var webSocketClient: WebSocketClient
    private lateinit var db: AgentDatabase
    private val scope = CoroutineScope(Dispatchers.IO)

    override fun onCreate() {
        super.onCreate()
        db = AgentDatabase.getDatabase(this)
        startForegroundServiceNotification()

        webSocketClient = WebSocketClient { event ->
            handleIncomingEvent(event)
        }
        webSocketClient.connect()
    }

    private fun startForegroundServiceNotification() {
        val notification = NotificationCompat.Builder(this, AgentCompanionApp.CHANNEL_SERVICE)
            .setContentTitle("Agent Companion Active")
            .setContentText("Connected & listening for desktop AI agent notifications")
            .setSmallIcon(android.R.drawable.ic_popup_sync)
            .setOngoing(true)
            .build()

        startForeground(1001, notification)
    }

    private fun handleIncomingEvent(event: EventEntity) {
        scope.launch {
            db.eventDao().insertEvent(event)
        }

        if (event.severity == "critical" || event.eventType == "waiting_for_input") {
            triggerFullScreenAlert(event)
        }
    }

    private fun triggerFullScreenAlert(event: EventEntity) {
        val fullScreenIntent = Intent(this, FullScreenAlertActivity::class.java).apply {
            flags = Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP
            putExtra("EVENT_ID", event.eventId)
            putExtra("TITLE", event.title)
            putExtra("MESSAGE", event.message)
            putExtra("AGENT", event.agent)
        }

        val fullScreenPendingIntent = PendingIntent.getActivity(
            this, 0, fullScreenIntent, PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE
        )

        val alertNotification = NotificationCompat.Builder(this, AgentCompanionApp.CHANNEL_ALERTS)
            .setSmallIcon(android.R.drawable.ic_dialog_alert)
            .setContentTitle(event.title)
            .setContentText(event.message)
            .setPriority(NotificationCompat.PRIORITY_MAX)
            .setCategory(NotificationCompat.CATEGORY_ALARM)
            .setFullScreenIntent(fullScreenPendingIntent, true)
            .setAutoCancel(true)
            .build()

        startActivity(fullScreenIntent)
    }

    override fun onDestroy() {
        super.onDestroy()
        webSocketClient.disconnect()
    }

    override fun onBind(intent: Intent?): IBinder? = null
}
