package com.kryos;

import java.util.Arrays;
import java.util.Objects;

/** Demonstrates stable insertion sort without modifying the input. */
public final class InsertionSortExample {
    private InsertionSortExample() {
    }

    public static int[] sortedCopy(int[] values) {
        Objects.requireNonNull(values, "values");
        int[] sorted = values.clone();
        for (int index = 1; index < sorted.length; index++) {
            int value = sorted[index];
            int previous = index - 1;
            while (previous >= 0 && sorted[previous] > value) {
                sorted[previous + 1] = sorted[previous];
                previous--;
            }
            sorted[previous + 1] = value;
        }
        return sorted;
    }

    public static void main(String[] args) {
        System.out.println(Arrays.toString(sortedCopy(new int[]{5, -1, 3, 3, 0})));
    }
}
