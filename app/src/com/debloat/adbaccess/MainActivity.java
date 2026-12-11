package com.debloat.adbaccess;

import android.app.Activity;
import android.os.Bundle;
import android.provider.Settings;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;

import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

public final class MainActivity extends Activity {
    private final ExecutorService worker = Executors.newSingleThreadExecutor();
    private PortProbe activeProbe;
    private Button checkButton;
    private Button cancelButton;
    private TextView resultView;

    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        LinearLayout content = new LinearLayout(this);
        content.setOrientation(LinearLayout.VERTICAL);
        int padding = Math.round(24 * getResources().getDisplayMetrics().density);
        content.setPadding(padding, padding, padding, padding);

        TextView heading = new TextView(this);
        heading.setTextSize(24);
        heading.setText("EnableGreyedADB Diagnostics");
        content.addView(heading);

        TextView explanation = new TextView(this);
        explanation.setText("Read-only diagnostics. Check the Android debugging setting and "
                + "try one local TCP connection to port 5555. No connection data is sent. "
                + "A reachable port does not identify or authenticate ADB.");
        content.addView(explanation);

        checkButton = new Button(this);
        checkButton.setText("Run local checks");
        checkButton.setOnClickListener(view -> startCheck());
        content.addView(checkButton);
        cancelButton = new Button(this);
        cancelButton.setText("Cancel");
        cancelButton.setEnabled(false);
        cancelButton.setOnClickListener(view -> cancelCheck());
        content.addView(cancelButton);

        resultView = new TextView(this);
        resultView.setText("Checks have not run.");
        resultView.setAccessibilityLiveRegion(TextView.ACCESSIBILITY_LIVE_REGION_POLITE);
        content.addView(resultView);
        ScrollView screen = new ScrollView(this);
        screen.addView(content);
        setContentView(screen);
    }

    private void startCheck() {
        if (activeProbe != null) return;
        PortProbe probe = new PortProbe(5555);
        activeProbe = probe;
        setRunning(true);
        resultView.setText("Checking local status…");
        worker.execute(() -> {
            String setting = readDebuggingSetting();
            PortProbe.Result result = probe.run();
            runOnUiThread(() -> {
                if (activeProbe != probe) return;
                activeProbe = null;
                setRunning(false);
                resultView.setText("Android debugging setting: " + setting
                        + "\nLocal port 5555: " + describe(result));
            });
        });
    }

    private String readDebuggingSetting() {
        try {
            String value = Settings.Global.getString(getContentResolver(), Settings.Global.ADB_ENABLED);
            if ("1".equals(value)) return "enabled";
            if ("0".equals(value)) return "disabled";
            return "unavailable";
        } catch (SecurityException denied) {
            return "access denied";
        } catch (RuntimeException unavailable) {
            return "unavailable";
        }
    }

    private static String describe(PortProbe.Result result) {
        switch (result) {
            case REACHABLE: return "reachable; ADB identity and authorization unverified";
            case REFUSED: return "connection refused";
            case TIMED_OUT: return "check timed out";
            case DENIED: return "check denied";
            case CANCELLED: return "check cancelled";
            default: return "check unavailable";
        }
    }

    private void setRunning(boolean running) {
        checkButton.setEnabled(!running);
        cancelButton.setEnabled(running);
    }

    private void cancelCheck() {
        PortProbe probe = activeProbe;
        if (probe == null) return;
        activeProbe = null;
        probe.cancel();
        setRunning(false);
        resultView.setText("Checks cancelled.");
    }

    @Override
    protected void onStop() {
        cancelCheck();
        super.onStop();
    }

    @Override
    protected void onDestroy() {
        cancelCheck();
        worker.shutdownNow();
        super.onDestroy();
    }
}
