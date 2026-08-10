package com.agentcompanion.app.service

import android.content.Intent
import android.os.Build
import android.service.quicksettings.Tile
import android.service.quicksettings.TileService
import androidx.annotation.RequiresApi

@RequiresApi(Build.VERSION_CODES.N)
class QuickSettingsTileService : TileService() {

    private var isMonitoringActive = false

    override fun onClick() {
        super.onClick()
        isMonitoringActive = !isMonitoringActive
        val serviceIntent = Intent(this, AgentCompanionService::class.java)

        if (isMonitoringActive) {
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
                startForegroundService(serviceIntent)
            } else {
                startService(serviceIntent)
            }
            qsTile.state = Tile.STATE_ACTIVE
            qsTile.label = "Monitoring Active"
        } else {
            stopService(serviceIntent)
            qsTile.state = Tile.STATE_INACTIVE
            qsTile.label = "Monitoring Off"
        }
        qsTile.updateTile()
    }
}
