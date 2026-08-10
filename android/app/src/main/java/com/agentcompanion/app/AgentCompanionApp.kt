package com.agentcompanion.app

import android.app.Application
import android.app.NotificationChannel
import android.app.NotificationManager
import android.content.Context
import android.os.Build

class AgentCompanionApp : Application() {

    override fun onCreate() {
        super.onCreate()
        createNotificationChannels()
    }

    private fun createNotificationChannels() {
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            val serviceChannel = NotificationChannel(
                CHANNEL_SERVICE,
                "Agent Companion Service",
                NotificationManager.IMPORTANCE_LOW
            ).apply {
                description = "Keeps connection alive to desktop AI agents"
            }

            val alertChannel = NotificationChannel(
                CHANNEL_ALERTS,
                "Agent Companion High-Priority Alerts",
                NotificationManager.IMPORTANCE_HIGH
            ).apply {
                description = "Loud unmissable alerts when AI agent requires input"
                enableVibration(true)
                setBypassDnd(true)
            }

            val manager = getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager
            manager.createNotificationChannel(serviceChannel)
            manager.createNotificationChannel(alertChannel)
        }
    }

    companion object {
        const val CHANNEL_SERVICE = "agent_companion_service_channel"
        const val CHANNEL_ALERTS = "agent_companion_alerts_channel"
    }
}
