package com.agentcompanion.app.ui

import android.content.Intent
import android.os.Build
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.layout.padding
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Modifier
import androidx.lifecycle.viewmodel.compose.viewModel
import com.agentcompanion.app.service.AgentCompanionService
import com.agentcompanion.app.service.BatteryOptimizationHelper
import com.agentcompanion.app.ui.dashboard.DashboardScreen
import com.agentcompanion.app.ui.dashboard.DashboardViewModel
import com.agentcompanion.app.ui.history.HistoryScreen
import com.agentcompanion.app.ui.history.HistoryViewModel
import com.agentcompanion.app.ui.stats.StatsScreen
import com.agentcompanion.app.ui.stats.StatsViewModel
import com.agentcompanion.app.ui.theme.AgentCompanionTheme

class MainActivity : ComponentActivity() {

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate()

        // Prompt user for battery optimization exemption to prevent OS service kill
        BatteryOptimizationHelper.requestIgnoreBatteryOptimizations(this)

        // Start Foreground Service automatically
        val serviceIntent = Intent(this, AgentCompanionService::class.java)
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            startForegroundService(serviceIntent)
        } else {
            startService(serviceIntent)
        }

        setContent {
            AgentCompanionTheme {
                MainScreen()
            }
        }
    }
}

@Composable
fun MainScreen() {
    var selectedTab by remember { mutableStateOf(0) }
    val dashboardViewModel: DashboardViewModel = viewModel()
    val historyViewModel: HistoryViewModel = viewModel()
    val statsViewModel: StatsViewModel = viewModel()

    Scaffold(
        bottomBar = {
            NavigationBar {
                NavigationBarItem(
                    selected = selectedTab == 0,
                    onClick = { selectedTab = 0 },
                    label = { Text("Dashboard") },
                    icon = { Text("🏠") }
                )
                NavigationBarItem(
                    selected = selectedTab == 1,
                    onClick = { selectedTab = 1 },
                    label = { Text("History") },
                    icon = { Text("📜") }
                )
                NavigationBarItem(
                    selected = selectedTab == 2,
                    onClick = { selectedTab = 2 },
                    label = { Text("Stats") },
                    icon = { Text("📊") }
                )
            }
        }
    ) { padding ->
        Surface(modifier = Modifier.padding(padding)) {
            when (selectedTab) {
                0 -> DashboardScreen(dashboardViewModel)
                1 -> HistoryScreen(historyViewModel)
                2 -> StatsScreen(statsViewModel)
            }
        }
    }
}
