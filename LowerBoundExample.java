package com.kryos;

import java.util.Objects;

/** Demonstrates binary search for an insertion position in ascending data. */
public final class LowerBoundExample {
    private LowerBoundExample() {
    }

    /** Returns the first index with value >= target, or length when absent. */
    public static int lowerBound(int[] values, int target) {
        Objects.requireNonNull(values, "values");
        int left = 0;
        int right = values.length;
        while (left < right) {
            int middle = left + (right - left) / 2;
            if (values[middle] < target) {
                left = middle + 1;
            } else {
                right = middle;
            }
        }
        return left;
    }

    public static void main(String[] args) {
        int[] values = {1, 3, 3, 7};
        System.out.println(lowerBound(values, 3));
        System.out.println(lowerBound(values, 9));
    }
}
