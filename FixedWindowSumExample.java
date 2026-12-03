package com.kryos;

import java.util.Objects;

/** Finds the largest sum of a contiguous window with a fixed size. */
public final class FixedWindowSumExample {
    private FixedWindowSumExample() {
    }

    /** Requires 1 <= windowSize <= values.length; uses long to avoid int overflow. */
    public static long maximumSum(int[] values, int windowSize) {
        Objects.requireNonNull(values, "values");
        if (windowSize < 1 || windowSize > values.length) {
            throw new IllegalArgumentException("windowSize must be between 1 and values.length");
        }
        long sum = 0;
        for (int index = 0; index < windowSize; index++) {
            sum += values[index];
        }
        long best = sum;
        for (int index = windowSize; index < values.length; index++) {
            sum += (long) values[index] - values[index - windowSize];
            best = Math.max(best, sum);
        }
        return best;
    }

    public static void main(String[] args) {
        System.out.println(maximumSum(new int[]{2, -1, 5, 3, -2}, 3));
    }
}
