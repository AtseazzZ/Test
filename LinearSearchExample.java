package com.kryos;

import java.util.Objects;

/** Finds the first occurrence of a target in an unsorted array. */
public final class LinearSearchExample {
    private LinearSearchExample() {
    }

    /** Returns the first matching index, or -1 when absent. */
    public static int indexOf(int[] values, int target) {
        Objects.requireNonNull(values, "values");
        for (int index = 0; index < values.length; index++) {
            if (values[index] == target) {
                return index;
            }
        }
        return -1;
    }

    public static void main(String[] args) {
        System.out.println(indexOf(new int[]{7, 2, 7, 4}, 7));
        System.out.println(indexOf(new int[]{7, 2, 7, 4}, 9));
    }
}
