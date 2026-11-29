package com.kryos;

import java.util.Objects;

/** Demonstrates iterative binary search in an ascending sorted array. */
public final class BinarySearchExample {
    private BinarySearchExample() {
    }

    /** Returns an index of the target, or -1 when the target is absent. */
    public static int search(int[] values, int target) {
        Objects.requireNonNull(values, "values");
        int left = 0;
        int right = values.length - 1;

        while (left <= right) {
            int middle = left + (right - left) / 2;
            if (values[middle] == target) {
                return middle;
            }
            if (values[middle] < target) {
                left = middle + 1;
            } else {
                right = middle - 1;
            }
        }
        return -1;
    }

    public static void main(String[] args) {
        int[] values = {1, 3, 5, 7, 9};
        System.out.println("Index of 7: " + search(values, 7));
        System.out.println("Index of 4: " + search(values, 4));
    }
}
