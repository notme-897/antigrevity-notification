package com.agentcompanion.app.ui.alert

import android.os.Bundle
import android.view.WindowManager
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.animation.core.*
import androidx.compose.foundation.background
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.agentcompanion.app.data.remote.ActionRequestDto
import com.agentcompanion.app.data.remote.ApiService
import com.agentcompanion.app.service.AlarmSoundManager
import com.agentcompanion.app.service.FlashlightManager
import com.agentcompanion.app.service.VibrationManager
import com.agentcompanion.app.ui.theme.AgentCompanionTheme
import com.agentcompanion.app.ui.theme.RedPrimary
import kotlinx.coroutines.*
import retrofit2.Retrofit
import retrofit2.converter.gson.GsonConverterFactory

class FullScreenAlertActivity : ComponentActivity() {

    private lateinit var alarmSoundManager: AlarmSoundManager
    private lateinit var vibrationManager: VibrationManager
    private lateinit var flashlightManager: FlashlightManager
    private val activityScope = CoroutineScope(Dispatchers.Main + Job())
    private var eventId: String = ""

    private val apiService: ApiService by lazy {
        Retrofit.Builder()
            .baseUrl("http://10.0.2.2:8000/")
            .addConverterFactory(GsonConverterFactory.create())
            .build()
            .create(ApiService::class.java)
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate()

        window.addFlags(
            WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON or
                    WindowManager.LayoutParams.FLAG_DISMISS_KEYGUARD or
                    WindowManager.LayoutParams.FLAG_SHOW_WHEN_LOCKED or
                    WindowManager.LayoutParams.FLAG_TURN_SCREEN_ON
        )

        alarmSoundManager = AlarmSoundManager(this)
        vibrationManager = VibrationManager(this)
        flashlightManager = FlashlightManager(this)

        eventId = intent.getStringExtra("EVENT_ID") ?: ""
        val title = intent.getStringExtra("TITLE") ?: "🔴 AGENT WAITING"
        val message = intent.getStringExtra("MESSAGE") ?: "Google Antigravity requires your attention."
        val agent = intent.getStringExtra("AGENT") ?: "Antigravity"

        startAlertLoop()

        setContent {
            AgentCompanionTheme {
                FullScreenAlertContent(
                    agent = agent,
                    title = title,
                    message = message,
                    onContinue = { handleAction("continue") },
                    onDismiss = { handleAction("dismiss") },
                    onSnooze = { handleAction("snooze", snoozeMinutes = 2) },
                    onOpenLaptop = { handleAction("open_laptop") }
                )
            }
        }
    }

    private fun startAlertLoop() {
        alarmSoundManager.startLoudAlarm()
        vibrationManager.startContinuousVibration()
        flashlightManager.startFlashlightStrobe(activityScope)

        // Repeat alarm sound and vibration burst every 30 seconds until user interacts
        activityScope.launch(Dispatchers.IO) {
            while (isActive) {
                delay(30000)
                withContext(Dispatchers.Main) {
                    alarmSoundManager.startLoudAlarm()
                    vibrationManager.startContinuousVibration()
                }
            }
        }
    }

    private fun handleAction(action: String, snoozeMinutes: Int? = null) {
        activityScope.launch(Dispatchers.IO) {
            try {
                if (eventId.isNotEmpty()) {
                    apiService.sendAction(eventId, ActionRequestDto(action, snoozeMinutes))
                }
            } catch (e: Exception) {
                // Fallback logged silently
            } finally {
                withContext(Dispatchers.Main) {
                    dismissAlert()
                }
            }
        }
    }

    private fun dismissAlert() {
        alarmSoundManager.stopAlarm()
        vibrationManager.stopVibration()
        flashlightManager.stopFlashlightStrobe()
        activityScope.cancel()
        finish()
    }

    override fun onDestroy() {
        super.onDestroy()
        alarmSoundManager.stopAlarm()
        vibrationManager.stopVibration()
        flashlightManager.stopFlashlightStrobe()
        activityScope.cancel()
    }
}

@Composable
fun FullScreenAlertContent(
    agent: String,
    title: String,
    message: String,
    onContinue: () -> Unit,
    onDismiss: () -> Unit,
    onSnooze: () -> Unit,
    onOpenLaptop: () -> Unit
) {
    val infiniteTransition = rememberInfiniteTransition(label = "FlashTransition")
    val alpha by infiniteTransition.animateFloat(
        initialValue = 0.3f,
        targetValue = 1.0f,
        animationSpec = infiniteRepeatable(
            animation = tween(500, easing = LinearEasing),
            repeatMode = RepeatMode.Reverse
        ),
        label = "AlphaAnim"
    )

    Surface(
        modifier = Modifier.fillMaxSize(),
        color = Color(0xFF0F0F0F)
    ) {
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(24.dp),
            horizontalAlignment = Alignment.CenterHorizontally,
            verticalArrangement = Arrangement.SpaceBetween
        ) {
            // Flash Warning Banner
            Box(
                modifier = Modifier
                    .fillMaxWidth()
                    .height(80.dp)
                    .background(RedPrimary.copy(alpha = alpha), shape = RoundedCornerShape(16.dp)),
                contentAlignment = Alignment.Center
            ) {
                Text(
                    text = "🔴 $agent WAITING",
                    color = Color.White,
                    fontSize = 24.sp,
                    fontWeight = FontWeight.Black
                )
            }

            // Central Detail Box
            Column(
                horizontalAlignment = Alignment.CenterHorizontally,
                verticalArrangement = Arrangement.Center,
                modifier = Modifier.padding(vertical = 16.dp)
            ) {
                Text(
                    text = title,
                    color = Color.White,
                    fontSize = 22.sp,
                    fontWeight = FontWeight.Bold,
                    textAlign = TextAlign.Center
                )
                Spacer(modifier = Modifier.height(16.dp))
                Text(
                    text = message,
                    color = Color(0xFFB0BEC5),
                    fontSize = 18.sp,
                    textAlign = TextAlign.Center
                )
            }

            // Action Buttons
            Column(
                modifier = Modifier.fillMaxWidth(),
                verticalArrangement = Arrangement.spacedBy(12.dp)
            ) {
                Button(
                    onClick = onContinue,
                    modifier = Modifier.fillMaxWidth().height(56.dp),
                    colors = ButtonDefaults.buttonColors(containerColor = RedPrimary)
                ) {
                    Text("Continue", fontSize = 18.sp, fontWeight = FontWeight.Bold, color = Color.White)
                }

                Row(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalArrangement = Arrangement.spacedBy(12.dp)
                ) {
                    OutlinedButton(
                        onClick = onDismiss,
                        modifier = Modifier.weight(1f).height(50.dp)
                    ) {
                        Text("Dismiss", color = Color.White)
                    }

                    OutlinedButton(
                        onClick = onSnooze,
                        modifier = Modifier.weight(1f).height(50.dp)
                    ) {
                        Text("Snooze 2 min", color = Color.White)
                    }
                }

                Button(
                    onClick = onOpenLaptop,
                    modifier = Modifier.fillMaxWidth().height(50.dp),
                    colors = ButtonDefaults.buttonColors(containerColor = Color(0xFF37474F))
                ) {
                    Text("Open Laptop", color = Color.White)
                }
            }
        }
    }
}
