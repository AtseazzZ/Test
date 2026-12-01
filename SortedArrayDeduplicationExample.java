package com.kryos;

import java.util.Arrays;
import java.util.Objects;

/** Removes adjacent duplicates from an ascending sorted array. */
public final class SortedArrayDeduplicationExample {
    private SortedArrayDeduplicationExample() {
    }

    /** Returns a new array of unique values, preserving the input. */
    public static int[] uniqueCopy(int[] values) {
        Objects.requireNonNull(values, "values");
        int[] unique = new int[values.length];
        int count = 0;
        for (int value : values) {
            if (count == 0 || unique[count - 1] != value) {
                unique[count++] = value;
            }
        }
        return Arrays.copyOf(unique, count);
    }

    public static void main(String[] args) {
        System.out.println(Arrays.toString(uniqueCopy(new int[]{-1, -1, 0, 2, 2, 2})));
    }
}
