package com.kryos;

import java.util.Objects;

/** Finds the longest contiguous run of strictly increasing values. */
public final class LongestIncreasingRunExample {
    private LongestIncreasingRunExample() {
    }

    /** Returns 0 for an empty array; equal adjacent values start a new run. */
    public static int length(int[] values) {
        Objects.requireNonNull(values, "values");
        if (values.length == 0) {
            return 0;
        }
        int current = 1;
        int longest = 1;
        for (int index = 1; index < values.length; index++) {
            current = values[index] > values[index - 1] ? current + 1 : 1;
            longest = Math.max(longest, current);
        }
        return longest;
    }

    public static void main(String[] args) {
        System.out.println(length(new int[]{1, 3, 5, 4, 6, 7, 8}));
    }
}
