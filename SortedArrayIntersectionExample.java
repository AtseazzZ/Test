package com.kryos;

import java.util.Arrays;
import java.util.Objects;

/** Finds the distinct shared values of two ascending sorted arrays. */
public final class SortedArrayIntersectionExample {
    private SortedArrayIntersectionExample() {
    }

    /** Returns shared values in ascending order without modifying either input. */
    public static int[] intersect(int[] first, int[] second) {
        Objects.requireNonNull(first, "first");
        Objects.requireNonNull(second, "second");
        int[] shared = new int[Math.min(first.length, second.length)];
        int left = 0;
        int right = 0;
        int count = 0;
        while (left < first.length && right < second.length) {
            if (first[left] < second[right]) {
                left++;
            } else if (first[left] > second[right]) {
                right++;
            } else {
                int value = first[left];
                if (count == 0 || shared[count - 1] != value) {
                    shared[count++] = value;
                }
                left++;
                right++;
            }
        }
        return Arrays.copyOf(shared, count);
    }

    public static void main(String[] args) {
        int[] first = {-2, 1, 1, 3, 5};
        int[] second = {1, 1, 2, 5, 7};
        System.out.println(Arrays.toString(intersect(first, second)));
    }
}
