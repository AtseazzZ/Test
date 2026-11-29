package com.kryos;

import java.util.Arrays;
import java.util.Objects;

/** Demonstrates merging two ascending sorted arrays in linear time. */
public final class MergeSortedArraysExample {
    private MergeSortedArraysExample() {
    }

    /** Returns a new sorted array, preserving duplicates and both inputs. */
    public static int[] merge(int[] first, int[] second) {
        Objects.requireNonNull(first, "first");
        Objects.requireNonNull(second, "second");
        int[] merged = new int[Math.addExact(first.length, second.length)];
        int left = 0;
        int right = 0;
        int index = 0;

        while (left < first.length && right < second.length) {
            if (first[left] <= second[right]) {
                merged[index++] = first[left++];
            } else {
                merged[index++] = second[right++];
            }
        }
        while (left < first.length) {
            merged[index++] = first[left++];
        }
        while (right < second.length) {
            merged[index++] = second[right++];
        }
        return merged;
    }

    public static void main(String[] args) {
        int[] merged = merge(new int[]{1, 3, 5}, new int[]{2, 3, 6});
        System.out.println(Arrays.toString(merged));
    }
}
