package com.kryos;

import java.util.Arrays;
import java.util.Objects;

/** Demonstrates prefix sums for constant-time range sum queries. */
public final class PrefixSumsExample {
    private PrefixSumsExample() {
    }

    /** Returns length + 1 sums; prefix[end] - prefix[start] sums [start, end). */
    public static long[] build(int[] values) {
        Objects.requireNonNull(values, "values");
        long[] prefix = new long[Math.addExact(values.length, 1)];
        for (int index = 0; index < values.length; index++) {
            prefix[index + 1] = prefix[index] + values[index];
        }
        return prefix;
    }

    public static void main(String[] args) {
        long[] prefix = build(new int[]{2, -1, 5, 3});
        System.out.println(Arrays.toString(prefix));
        System.out.println("Sum of indices [1, 4): " + (prefix[4] - prefix[1]));
    }
}
