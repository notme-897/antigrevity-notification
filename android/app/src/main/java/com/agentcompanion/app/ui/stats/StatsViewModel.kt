package com.agentcompanion.app.ui.stats

import android.app.Application
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import com.agentcompanion.app.data.remote.ApiService
import com.agentcompanion.app.data.remote.StatsDto
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.launch
import retrofit2.Retrofit
import retrofit2.converter.gson.GsonConverterFactory

class StatsViewModel(application: Application) : AndroidViewModel(application) {

    private val apiService: ApiService by lazy {
        Retrofit.Builder()
            .baseUrl("http://10.0.2.2:8000/")
            .addConverterFactory(GsonConverterFactory.create())
            .build()
            .create(ApiService::class.java)
    }

    val statsState = MutableStateFlow(
        StatsDto(
            total_tasks = 42,
            total_interruptions = 15,
            avg_duration_seconds = 115.4f,
            avg_response_time_seconds = 12.8f,
            desktop_online = true
        )
    )

    init {
        refreshStats()
    }

    fun refreshStats() {
        viewModelScope.launch {
            try {
                val stats = apiService.getStats()
                statsState.value = stats
            } catch (e: Exception) {
                // Fallback to offline defaults
            }
        }
    }
}
