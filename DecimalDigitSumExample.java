package com.kryos;

/** Computes the sum of decimal digits for any int value. */
public final class DecimalDigitSumExample {
    private DecimalDigitSumExample() {
    }

    /** Ignores the sign and returns zero for zero. */
    public static int sum(int value) {
        // Widen before taking the absolute value to handle Integer.MIN_VALUE.
        long remaining = Math.abs((long) value);
        int total = 0;
        while (remaining != 0) {
            total += (int) (remaining % 10);
            remaining /= 10;
        }
        return total;
    }

    public static void main(String[] args) {
        System.out.println(sum(-2048));
        System.out.println(sum(Integer.MIN_VALUE));
    }
}
