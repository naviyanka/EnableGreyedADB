package com.skyworth.adbtrigger;

import android.app.Activity;
import android.content.ComponentName;
import android.content.Intent;
import android.os.Bundle;
import android.widget.Toast;

public class MainActivity extends Activity {
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        // The HY0001 SysCtlBroadcastReceiver reads intent.getStringExtra("status")
        // and returns early without it, so an action-only broadcast never takes the
        // enable branch. The extra must be the STRING "true" (not a boolean), sent to
        // the explicit receiver component. Confirmed on build C10.5.0-20250818 (issue #40).
        Intent intent = new Intent("com.skyworth.sysctl.action.ENABLE_ADB");
        intent.setComponent(new ComponentName(
            "com.skyworth.sysctl.provider",
            "com.skyworth.sysctl.provider.SysCtlBroadcastReceiver"));
        intent.putExtra("status", "true");
        sendBroadcast(intent);
        Toast.makeText(this, "ENABLE_ADB sent — verify adbd is running before assuming success", Toast.LENGTH_LONG).show();
        finish();
    }
}
