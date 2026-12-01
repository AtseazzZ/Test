package com.kryos;

import java.util.Objects;

/** Demonstrates Kadane's algorithm for a nonempty contiguous subarray. */
public final class MaximumSubarraySumExample {
    private MaximumSubarraySumExample() {
    }

    /** Uses long sums to accommodate arrays containing large int values. */
    public static long maximumSum(int[] values) {
        Objects.requireNonNull(values, "values");
        if (values.length == 0) {
            throw new IllegalArgumentException("values must not be empty");
        }
        long endingHere = values[0];
        long best = endingHere;
        for (int index = 1; index < values.length; index++) {
            endingHere = Math.max((long) values[index], endingHere + values[index]);
            best = Math.max(best, endingHere);
        }
        return best;
    }

    public static void main(String[] args) {
        System.out.println(maximumSum(new int[]{-2, 1, -3, 4, -1, 2, 1, -5, 4}));
        System.out.println(maximumSum(new int[]{-7, -2, -5}));
    }
}
