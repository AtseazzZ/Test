package com.kryos;

import java.util.Arrays;
import java.util.Objects;

/** Moves zero values to the end while retaining the order of other values. */
public final class MoveZerosExample {
    private MoveZerosExample() {
    }

    /** Returns a new array and leaves the input unchanged. */
    public static int[] moveZeros(int[] values) {
        Objects.requireNonNull(values, "values");
        int[] result = new int[values.length];
        int next = 0;
        for (int value : values) {
            if (value != 0) {
                result[next++] = value;
            }
        }
        return result;
    }

    public static void main(String[] args) {
        int[] values = {0, 3, 0, -1, 5};
        System.out.println(Arrays.toString(moveZeros(values)));
    }
}
