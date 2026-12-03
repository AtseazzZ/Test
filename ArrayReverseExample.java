package com.kryos;

import java.util.Arrays;
import java.util.Objects;

/** Demonstrates reversing an array while preserving the original. */
public final class ArrayReverseExample {
    private ArrayReverseExample() {
    }

    public static int[] reversedCopy(int[] values) {
        Objects.requireNonNull(values, "values");
        int[] reversed = new int[values.length];
        for (int index = 0; index < values.length; index++) {
            reversed[index] = values[values.length - 1 - index];
        }
        return reversed;
    }

    public static void main(String[] args) {
        System.out.println(Arrays.toString(reversedCopy(new int[]{1, 2, 3, 4})));
    }
}
