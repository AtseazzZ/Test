package com.kryos;

import java.util.Arrays;
import java.util.Objects;

/** Demonstrates rotating an array without modifying its input. */
public final class ArrayRotationExample {
    private ArrayRotationExample() {
    }

    /** Positive distances rotate right; negative distances rotate left. */
    public static int[] rotate(int[] values, int distance) {
        Objects.requireNonNull(values, "values");
        int[] rotated = new int[values.length];
        if (values.length == 0) {
            return rotated;
        }
        int shift = Math.floorMod(distance, values.length);
        int split = values.length - shift;
        System.arraycopy(values, split, rotated, 0, shift);
        System.arraycopy(values, 0, rotated, shift, split);
        return rotated;
    }

    public static void main(String[] args) {
        int[] values = {1, 2, 3, 4, 5};
        System.out.println(Arrays.toString(rotate(values, 2)));
        System.out.println(Arrays.toString(rotate(values, -2)));
    }
}
