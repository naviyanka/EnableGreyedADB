package com.debloat.adbdiagnostics;

import android.app.Activity;
import android.content.ClipData;
import android.content.ClipboardManager;
import android.os.Build;
import android.os.Bundle;
import android.provider.Settings;
import android.view.View;
import android.widget.Button;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import android.widget.Toast;

import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

public final class MainActivity extends Activity {
    private final ExecutorService worker = Executors.newSingleThreadExecutor();
    private PortProbe activeProbe;
    private Button checkButton;
    private Button cancelButton;
    private Button copyButton;
    private TextView resultView;
    private String lastReport;

    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        float density = getResources().getDisplayMetrics().density;
        int padding = Math.round(32 * density);
        int spacing = Math.round(12 * density);

        LinearLayout content = new LinearLayout(this);
        content.setOrientation(LinearLayout.VERTICAL);
        content.setPadding(padding, padding, padding, padding);

        TextView heading = new TextView(this);
        heading.setTextSize(28);
        heading.setText("EnableGreyedADB Diagnostics");
        content.addView(heading);

        addSpacer(content, spacing);

        TextView status = new TextView(this);
        status.setTextSize(16);
        status.setText("Experimental read-only diagnostic companion. "
                + "This application does not enable ADB or change any device setting.");
        content.addView(status);

        addSpacer(content, spacing);

        TextView info = new TextView(this);
        info.setTextSize(14);
        info.setText("Android " + Build.VERSION.RELEASE + " (API " + Build.VERSION.SDK_INT + ")");
        content.addView(info);

        addSpacer(content, spacing * 2);

        checkButton = new Button(this);
        checkButton.setTextSize(18);
        checkButton.setText("Run local checks");
        checkButton.setFocusable(true);
        checkButton.setNextFocusDownId(View.NO_ID);
        checkButton.setOnClickListener(view -> startCheck());
        content.addView(checkButton);

        addSpacer(content, spacing);

        cancelButton = new Button(this);
        cancelButton.setTextSize(18);
        cancelButton.setText("Cancel");
        cancelButton.setEnabled(false);
        cancelButton.setFocusable(true);
        cancelButton.setOnClickListener(view -> cancelCheck());
        content.addView(cancelButton);

        addSpacer(content, spacing);

        copyButton = new Button(this);
        copyButton.setTextSize(18);
        copyButton.setText("Copy results");
        copyButton.setEnabled(false);
        copyButton.setFocusable(true);
        copyButton.setOnClickListener(view -> copyResults());
        content.addView(copyButton);

        addSpacer(content, spacing * 2);

        resultView = new TextView(this);
        resultView.setTextSize(18);
        resultView.setText("Checks have not run.");
        resultView.setAccessibilityLiveRegion(TextView.ACCESSIBILITY_LIVE_REGION_POLITE);
        content.addView(resultView);

        addSpacer(content, spacing * 2);

        TextView explanation = new TextView(this);
        explanation.setTextSize(13);
        explanation.setText("What these checks mean:\n"
                + "• Debugging setting: reads the Android adb_enabled flag. "
                + "\"enabled\" means the system flag is set, not that a connection is possible.\n"
                + "• Port 5555: attempts one local TCP connection. "
                + "\"reachable\" means something is listening on that port. "
                + "It does not confirm ADB identity, authentication, or remote access.");
        content.addView(explanation);

        ScrollView screen = new ScrollView(this);
        screen.addView(content);
        setContentView(screen);

        checkButton.requestFocus();
    }

    private static void addSpacer(LinearLayout parent, int height) {
        View spacer = new View(parent.getContext());
        spacer.setLayoutParams(new LinearLayout.LayoutParams(
                LinearLayout.LayoutParams.MATCH_PARENT, height));
        parent.addView(spacer);
    }

    private void startCheck() {
        if (activeProbe != null) return;
        PortProbe probe = new PortProbe(5555);
        activeProbe = probe;
        setRunning(true);
        copyButton.setEnabled(false);
        lastReport = null;
        resultView.setText("Checking local status…");
        worker.execute(() -> {
            String setting = readDebuggingSetting();
            PortProbe.Result result = probe.run();
            runOnUiThread(() -> {
                if (activeProbe != probe) return;
                activeProbe = null;
                setRunning(false);
                lastReport = formatReport(setting, result);
                resultView.setText(lastReport);
                copyButton.setEnabled(true);
            });
        });
    }

    private String readDebuggingSetting() {
        try {
            String value = Settings.Global.getString(
                    getContentResolver(), Settings.Global.ADB_ENABLED);
            if ("1".equals(value)) return "enabled";
            if ("0".equals(value)) return "disabled";
            return "unavailable";
        } catch (SecurityException denied) {
            return "access denied";
        } catch (RuntimeException unavailable) {
            return "unavailable";
        }
    }

    private String formatReport(String setting, PortProbe.Result result) {
        return "Android debugging setting: " + setting
                + "\nLocal port 5555: " + describe(result)
                + "\n\nAndroid " + Build.VERSION.RELEASE
                + " (API " + Build.VERSION.SDK_INT + ")";
    }

    private static String describe(PortProbe.Result result) {
        switch (result) {
            case REACHABLE: return "reachable (ADB identity and authorization unverified)";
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
        copyButton.setEnabled(false);
        lastReport = null;
        resultView.setText("Checks cancelled.");
    }

    private void copyResults() {
        if (lastReport == null) return;
        ClipboardManager clipboard = (ClipboardManager) getSystemService(CLIPBOARD_SERVICE);
        if (clipboard != null) {
            clipboard.setPrimaryClip(
                    ClipData.newPlainText("ADB Diagnostics", lastReport));
            Toast.makeText(this, "Copied to clipboard", Toast.LENGTH_SHORT).show();
        }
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
