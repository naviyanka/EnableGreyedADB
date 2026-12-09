package com.skyworth.adbtrigger;

import android.app.Activity;
import android.content.Intent;
import android.os.Bundle;
import android.widget.Toast;

public class MainActivity extends Activity {
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        sendBroadcast(new Intent("com.skyworth.sysctl.action.ENABLE_ADB"));
        Toast.makeText(this, "ENABLE_ADB broadcast sent", Toast.LENGTH_LONG).show();
        finish();
    }
}
