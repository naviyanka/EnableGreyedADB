package com.debloat.adbaccess;

import java.io.IOException;
import java.net.ConnectException;
import java.net.InetAddress;
import java.net.InetSocketAddress;
import java.net.Socket;
import java.net.SocketTimeoutException;
import java.util.Locale;

final class PortProbe {
    enum Result {
        REACHABLE, REFUSED, TIMED_OUT, DENIED, UNAVAILABLE, CANCELLED
    }

    private static final int TIMEOUT_MS = 1200;
    private final int port;
    private Socket socket;
    private boolean cancelled;

    PortProbe(int port) {
        this.port = port;
    }

    Result run() {
        try (Socket connection = new Socket()) {
            synchronized (this) {
                if (cancelled) return Result.CANCELLED;
                socket = connection;
            }
            InetAddress loopback = InetAddress.getByAddress(new byte[]{127, 0, 0, 1});
            connection.connect(new InetSocketAddress(loopback, port), TIMEOUT_MS);
            return unlessCancelled(Result.REACHABLE);
        } catch (IOException | SecurityException failure) {
            return unlessCancelled(classify(failure));
        } finally {
            synchronized (this) {
                socket = null;
            }
        }
    }

    synchronized void cancel() {
        cancelled = true;
        if (socket != null) {
            try {
                socket.close();
            } catch (IOException ignored) {
                // Cancellation still suppresses the result if closure fails.
            }
        }
    }

    private synchronized Result unlessCancelled(Result result) {
        return cancelled ? Result.CANCELLED : result;
    }

    static Result classify(Exception failure) {
        if (failure instanceof SocketTimeoutException) return Result.TIMED_OUT;
        for (Throwable cause = failure; cause != null; cause = cause.getCause()) {
            if (cause instanceof SecurityException) return Result.DENIED;
            String message = cause.getMessage();
            if (message == null) continue;
            String detail = message.toLowerCase(Locale.ROOT);
            if (detail.contains("eacces") || detail.contains("eperm")
                    || detail.contains("permission denied") || detail.contains("operation not permitted")) {
                return Result.DENIED;
            }
            if (failure instanceof ConnectException
                    && (detail.contains("econnrefused") || detail.contains("connection refused"))) {
                return Result.REFUSED;
            }
        }
        return Result.UNAVAILABLE;
    }
}
