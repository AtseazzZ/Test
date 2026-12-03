package com.kryos;

import java.util.LinkedHashMap;
import java.util.Map;
import java.util.Objects;

/** Counts integer occurrences, preserving the order values first appear. */
public final class FrequencyCountExample {
    private FrequencyCountExample() {
    }

    public static Map<Integer, Integer> count(int[] values) {
        Objects.requireNonNull(values, "values");
        Map<Integer, Integer> frequencies = new LinkedHashMap<>();
        for (int value : values) {
            frequencies.merge(value, 1, Integer::sum);
        }
        return frequencies;
    }

    public static void main(String[] args) {
        System.out.println(count(new int[]{3, 1, 3, -2, 1, 3}));
    }
}
