package com.agentcompanion.app.service

import android.content.Context
import android.hardware.camera2.CameraManager
import android.os.Build
import android.util.Log
import kotlinx.coroutines.*

class FlashlightManager(private val context: Context) {

    private var cameraManager: CameraManager? = null
    private var cameraId: String? = null
    private var isFlashing = false
    private var flashJob: Job? = null

    init {
        try {
            cameraManager = context.getSystemService(Context.CAMERA_SERVICE) as CameraManager
            cameraId = cameraManager?.cameraIdList?.firstOrNull { id ->
                val chars = cameraManager?.getCameraCharacteristics(id)
                chars?.get(android.hardware.camera2.CameraCharacteristics.FLASH_INFO_AVAILABLE) == true
            }
        } catch (e: Exception) {
            Log.e("FlashlightManager", "Error initializing camera manager: ${e.message}")
        }
    }

    fun startFlashlightStrobe(scope: CoroutineScope) {
        if (cameraId == null || isFlashing) return
        isFlashing = true

        flashJob = scope.launch(Dispatchers.IO) {
            var state = false
            while (isFlashing && isActive) {
                try {
                    state = !state
                    cameraManager?.setTorchMode(cameraId!!, state)
                    delay(300)
                } catch (e: Exception) {
                    Log.e("FlashlightManager", "Strobe error: ${e.message}")
                    break
                }
            }
            // Turn off torch when done
            try {
                cameraManager?.setTorchMode(cameraId!!, false)
            } catch (e: Exception) {}
        }
    }

    fun stopFlashlightStrobe() {
        isFlashing = false
        flashJob?.cancel()
        flashJob = null
        try {
            if (cameraId != null) {
                cameraManager?.setTorchMode(cameraId!!, false)
            }
        } catch (e: Exception) {}
    }
}
