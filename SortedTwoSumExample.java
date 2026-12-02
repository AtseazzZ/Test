package com.kryos;

import java.util.Arrays;
import java.util.Objects;

/** Finds two distinct positions whose values sum to a target in sorted data. */
public final class SortedTwoSumExample {
    private SortedTwoSumExample() {
    }

    /** Returns two ascending indices, or an empty array when no pair exists. */
    public static int[] findPair(int[] values, long target) {
        Objects.requireNonNull(values, "values");
        int left = 0;
        int right = values.length - 1;
        while (left < right) {
            long sum = (long) values[left] + values[right];
            if (sum == target) {
                return new int[]{left, right};
            }
            if (sum < target) {
                left++;
            } else {
                right--;
            }
        }
        return new int[0];
    }

    public static void main(String[] args) {
        System.out.println(Arrays.toString(findPair(new int[]{-3, 1, 2, 4, 8}, 5)));
        System.out.println(Arrays.toString(findPair(new int[]{1, 2, 3}, 9)));
    }
}
