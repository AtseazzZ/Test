package com.kryos;

import java.util.Arrays;
import java.util.Objects;

/** Demonstrates selection sort without modifying the input array. */
public final class SelectionSortExample {
    private SelectionSortExample() {
    }

    public static int[] sortedCopy(int[] values) {
        Objects.requireNonNull(values, "values");
        int[] sorted = values.clone();
        for (int index = 0; index < sorted.length - 1; index++) {
            int minimum = index;
            for (int candidate = index + 1; candidate < sorted.length; candidate++) {
                if (sorted[candidate] < sorted[minimum]) {
                    minimum = candidate;
                }
            }
            int previous = sorted[index];
            sorted[index] = sorted[minimum];
            sorted[minimum] = previous;
        }
        return sorted;
    }

    public static void main(String[] args) {
        System.out.println(Arrays.toString(sortedCopy(new int[]{4, -1, 4, 2, 0})));
    }
}
