package com.agentcompanion.app.data.remote

import com.agentcompanion.app.data.local.EventEntity
import retrofit2.Response
import retrofit2.http.Body
import retrofit2.http.GET
import retrofit2.http.POST
import retrofit2.http.Path

data class ActionRequestDto(val action: String, val snooze_minutes: Int? = 2)

data class StatsDto(
    val total_tasks: Int,
    val total_interruptions: Int,
    val avg_duration_seconds: Float,
    val avg_response_time_seconds: Float,
    val desktop_online: Boolean
)

interface ApiService {
    @GET("api/v1/events")
    suspend fun getEvents(): List<EventEntity>

    @POST("api/v1/events/{id}/action")
    suspend fun sendAction(
        @Path("id") eventId: String,
        @Body actionReq: ActionRequestDto
    ): Response<Unit>

    @GET("api/v1/stats")
    suspend fun getStats(): StatsDto
}
