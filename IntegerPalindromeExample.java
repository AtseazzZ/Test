package com.kryos;

/** Checks decimal palindromes by reversing only half the digits. */
public final class IntegerPalindromeExample {
    private IntegerPalindromeExample() {
    }

    /** Negative values are not palindromes; zero is a palindrome. */
    public static boolean isPalindrome(int value) {
        if (value < 0 || (value != 0 && value % 10 == 0)) {
            return false;
        }
        int reversedHalf = 0;
        while (value > reversedHalf) {
            reversedHalf = reversedHalf * 10 + value % 10;
            value /= 10;
        }
        return value == reversedHalf || value == reversedHalf / 10;
    }

    public static void main(String[] args) {
        System.out.println(isPalindrome(12321));
        System.out.println(isPalindrome(123));
    }
}
