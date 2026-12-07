package com.kryos;

import java.util.Arrays;
import java.util.Objects;

/** Builds the maximum value seen at each position in an array. */
public final class RunningMaximumExample {
    private RunningMaximumExample() {
    }

    /** Returns an empty array for empty input, preserving the input. */
    public static int[] build(int[] values) {
        Objects.requireNonNull(values, "values");
        int[] result = new int[values.length];
        int maximum = Integer.MIN_VALUE;
        for (int index = 0; index < values.length; index++) {
            maximum = Math.max(maximum, values[index]);
            result[index] = maximum;
        }
        return result;
    }

    public static void main(String[] args) {
        System.out.println(Arrays.toString(build(new int[]{-4, -7, 2, 1, 5})));
    }
}
