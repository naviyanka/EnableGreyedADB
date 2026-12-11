package com.debloat.adbdiagnostics;

import java.io.IOException;
import java.net.ConnectException;
import java.net.InetAddress;
import java.net.ServerSocket;
import java.net.SocketException;
import java.net.SocketTimeoutException;

public final class PortProbeTest {
    private static int passed = 0;

    public static void main(String[] args) throws Exception {
        // Error classification
        expect("timeout", PortProbe.Result.TIMED_OUT, PortProbe.classify(new SocketTimeoutException()));
        expect("security", PortProbe.Result.DENIED, PortProbe.classify(new SecurityException()));
        expect("eperm", PortProbe.Result.DENIED, PortProbe.classify(new SocketException("connect: EPERM")));
        expect("refused", PortProbe.Result.REFUSED, PortProbe.classify(new ConnectException("Connection refused")));
        expect("no-route", PortProbe.Result.UNAVAILABLE, PortProbe.classify(new ConnectException("No route")));
        expect("generic-io", PortProbe.Result.UNAVAILABLE, PortProbe.classify(new IOException()));

        // Live probe behavior
        InetAddress loopback = InetAddress.getByAddress(new byte[]{127, 0, 0, 1});
        int port;
        try (ServerSocket listener = new ServerSocket(0, 1, loopback)) {
            port = listener.getLocalPort();
            expect("reachable", PortProbe.Result.REACHABLE, new PortProbe(port).run());

            // Pre-cancelled probe
            PortProbe cancelled = new PortProbe(port);
            cancelled.cancel();
            expect("pre-cancel", PortProbe.Result.CANCELLED, cancelled.run());
        }
        expect("after-close", PortProbe.Result.REFUSED, new PortProbe(port).run());

        // Repeated probes to same port return consistent results
        PortProbe.Result r1 = new PortProbe(port).run();
        PortProbe.Result r2 = new PortProbe(port).run();
        if (r1 != r2) throw new AssertionError("Repeated probe inconsistent: " + r1 + " vs " + r2);
        passed++;

        // Cancel during no active socket is safe
        PortProbe idle = new PortProbe(port);
        idle.cancel();
        idle.cancel();
        passed++;

        // Stale result suppression: cancel after run completes
        PortProbe completed = new PortProbe(port);
        PortProbe.Result before = completed.run();
        completed.cancel();
        if (before != PortProbe.Result.REFUSED)
            throw new AssertionError("Expected REFUSED, got " + before);
        passed++;

        System.out.println(passed + " probe behavior checks passed");
    }

    private static void expect(String label, PortProbe.Result expected, PortProbe.Result actual) {
        if (expected != actual)
            throw new AssertionError(label + ": expected " + expected + " but got " + actual);
        passed++;
    }
}
