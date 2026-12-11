package com.debloat.adbaccess;

import java.io.IOException;
import java.net.ConnectException;
import java.net.InetAddress;
import java.net.ServerSocket;
import java.net.SocketException;
import java.net.SocketTimeoutException;

public final class PortProbeTest {
    public static void main(String[] args) throws IOException {
        expect(PortProbe.Result.TIMED_OUT, PortProbe.classify(new SocketTimeoutException()));
        expect(PortProbe.Result.DENIED, PortProbe.classify(new SecurityException()));
        expect(PortProbe.Result.DENIED, PortProbe.classify(new SocketException("connect: EPERM")));
        expect(PortProbe.Result.REFUSED, PortProbe.classify(new ConnectException("Connection refused")));
        expect(PortProbe.Result.UNAVAILABLE, PortProbe.classify(new ConnectException("No route")));
        expect(PortProbe.Result.UNAVAILABLE, PortProbe.classify(new IOException()));
        InetAddress loopback = InetAddress.getByAddress(new byte[]{127, 0, 0, 1});
        int port;
        try (ServerSocket listener = new ServerSocket(0, 1, loopback)) {
            port = listener.getLocalPort();
            expect(PortProbe.Result.REACHABLE, new PortProbe(port).run());
            PortProbe cancelled = new PortProbe(port);
            cancelled.cancel();
            expect(PortProbe.Result.CANCELLED, cancelled.run());
        }
        expect(PortProbe.Result.REFUSED, new PortProbe(port).run());
        System.out.println("Nine probe behavior checks passed");
    }

    private static void expect(PortProbe.Result expected, PortProbe.Result actual) {
        if (expected != actual) throw new AssertionError("Expected " + expected + " but got " + actual);
    }
}
