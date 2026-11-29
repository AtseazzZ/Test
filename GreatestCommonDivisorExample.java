package com.kryos;

/** Demonstrates Euclid's algorithm for any pair of int values. */
public final class GreatestCommonDivisorExample {
    private GreatestCommonDivisorExample() {
    }

    /** Returns the nonnegative GCD; gcd(0, 0) is defined as 0. */
    public static long gcd(int first, int second) {
        // Widen before taking absolute values to handle Integer.MIN_VALUE.
        long left = Math.abs((long) first);
        long right = Math.abs((long) second);
        while (right != 0) {
            long remainder = left % right;
            left = right;
            right = remainder;
        }
        return left;
    }

    public static void main(String[] args) {
        System.out.println("gcd(48, 18): " + gcd(48, 18));
        System.out.println("gcd(-24, 0): " + gcd(-24, 0));
    }
}
