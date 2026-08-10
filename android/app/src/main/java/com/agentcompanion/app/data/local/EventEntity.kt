package com.agentcompanion.app.data.local

import androidx.room.Entity
import androidx.room.PrimaryKey

@Entity(tableName = "events")
data class EventEntity(
    @PrimaryKey val eventId: String,
    val agent: String,
    val eventType: String,
    val title: String,
    val message: String,
    val severity: String,
    val timestamp: String,
    val status: String = "pending"
)
