package com.agentcompanion.app.data.remote

import android.util.Log
import com.agentcompanion.app.data.local.EventEntity
import com.google.gson.Gson
import okhttp3.*

class WebSocketClient(private val listener: (EventEntity) -> Unit) {

    private val client = OkHttpClient()
    private var webSocket: WebSocket? = null
    private val gson = Gson()

    fun connect(wsUrl: String = "ws://10.0.2.2:8000/api/v1/ws") {
        val request = Request.Builder().url(wsUrl).build()
        webSocket = client.newWebSocket(request, object : WebSocketListener() {
            override fun onOpen(webSocket: WebSocket, response: Response) {
                Log.d("WebSocketClient", "Connected to Agent Companion WebSocket server")
            }

            override fun onMessage(webSocket: WebSocket, text: String) {
                try {
                    val event = gson.fromJson(text, EventEntity::class.java)
                    if (event != null && event.eventId.isNotEmpty()) {
                        listener(event)
                    }
                } catch (e: Exception) {
                    Log.e("WebSocketClient", "Failed to parse websocket message: ${e.message}")
                }
            }

            override fun onFailure(webSocket: WebSocket, t: Throwable, response: Response?) {
                Log.e("WebSocketClient", "WebSocket failure: ${t.message}")
            }
        })
    }

    fun disconnect() {
        webSocket?.close(1000, "App closed")
    }
}
