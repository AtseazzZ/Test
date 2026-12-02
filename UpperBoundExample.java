package com.kryos;

import java.util.Objects;

/** Finds the position after all occurrences of a value in sorted data. */
public final class UpperBoundExample {
    private UpperBoundExample() {
    }

    /** Returns the first index with value > target, or length when absent. */
    public static int upperBound(int[] values, int target) {
        Objects.requireNonNull(values, "values");
        int left = 0;
        int right = values.length;
        while (left < right) {
            int middle = left + (right - left) / 2;
            if (values[middle] <= target) {
                left = middle + 1;
            } else {
                right = middle;
            }
        }
        return left;
    }

    public static void main(String[] args) {
        int[] values = {1, 3, 3, 7};
        System.out.println(upperBound(values, 3));
        System.out.println(upperBound(values, 7));
    }
}
