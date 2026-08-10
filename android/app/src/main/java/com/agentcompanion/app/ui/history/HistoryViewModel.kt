package com.agentcompanion.app.ui.history

import android.app.Application
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import com.agentcompanion.app.data.local.AgentDatabase
import com.agentcompanion.app.data.local.EventEntity
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.flow.SharingStarted

class HistoryViewModel(application: Application) : AndroidViewModel(application) {

    private val db = AgentDatabase.getDatabase(application)
    val selectedFilter = MutableStateFlow("ALL")

    val filteredEvents: StateFlow<List<EventEntity>> = combine(
        db.eventDao().getAllEvents(),
        selectedFilter
    ) { events, filter ->
        when (filter) {
            "CRITICAL" -> events.filter { it.severity == "critical" }
            "COMPLETED" -> events.filter { it.eventType == "task_completed" }
            "ANTIGRAVITY" -> events.filter { it.agent == "Antigravity" }
            else -> events
        }
    }.stateIn(
        scope = viewModelScope,
        started = SharingStarted.WhileSubscribed(5000),
        initialValue = emptyList()
    )
}
