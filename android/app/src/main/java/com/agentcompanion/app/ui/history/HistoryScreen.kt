package com.agentcompanion.app.ui.history

import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.agentcompanion.app.data.local.EventEntity
import com.agentcompanion.app.ui.dashboard.EventCard

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun HistoryScreen(viewModel: HistoryViewModel) {
    val events by viewModel.filteredEvents.collectAsState()
    val activeFilter by viewModel.selectedFilter.collectAsState()

    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text("Notification History", fontWeight = FontWeight.Bold) }
            )
        }
    ) { padding ->
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(padding)
                .padding(16.dp)
        ) {
            // Filter Chips
            Row(
                modifier = Modifier.fillMaxWidth().padding(bottom = 12.dp),
                horizontalArrangement = Arrangement.spacedBy(8.dp)
            ) {
                FilterChip(
                    selected = activeFilter == "ALL",
                    onClick = { viewModel.selectedFilter.value = "ALL" },
                    label = { Text("All") }
                )
                FilterChip(
                    selected = activeFilter == "CRITICAL",
                    onClick = { viewModel.selectedFilter.value = "CRITICAL" },
                    label = { Text("Critical") }
                )
                FilterChip(
                    selected = activeFilter == "COMPLETED",
                    onClick = { viewModel.selectedFilter.value = "COMPLETED" },
                    label = { Text("Completed") }
                )
                FilterChip(
                    selected = activeFilter == "ANTIGRAVITY",
                    onClick = { viewModel.selectedFilter.value = "ANTIGRAVITY" },
                    label = { Text("Antigravity") }
                )
            }

            if (events.isEmpty()) {
                Box(
                    modifier = Modifier.fillMaxWidth().weight(1f),
                    contentAlignment = Alignment.Center
                ) {
                    Text("No history records found for current filter.", color = Color.Gray)
                }
            } else {
                LazyColumn(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    items(events) { event ->
                        EventCard(event)
                    }
                }
            }
        }
    }
}
