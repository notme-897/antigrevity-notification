package com.agentcompanion.app.data.local

import androidx.room.*
import kotlinx.coroutines.flow.Flow

@Dao
interface EventDao {
    @Query("SELECT * FROM events ORDER BY timestamp DESC")
    fun getAllEvents(): Flow<List<EventEntity>>

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insertEvent(event: EventEntity)

    @Query("UPDATE events SET status = :status WHERE eventId = :eventId")
    suspend fun updateEventStatus(eventId: String, status: String)

    @Query("DELETE FROM events")
    suspend fun clearAll()
}
