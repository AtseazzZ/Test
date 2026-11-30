package com.kryos;

import java.util.ArrayDeque;
import java.util.Deque;
import java.util.Objects;

/** Checks bracket nesting while ignoring other characters. */
public final class BalancedBracketsExample {
    private BalancedBracketsExample() {
    }

    public static boolean isBalanced(String text) {
        Objects.requireNonNull(text, "text");
        Deque<Character> expectedClosings = new ArrayDeque<>();
        for (int index = 0; index < text.length(); index++) {
            char current = text.charAt(index);
            switch (current) {
                case '(': expectedClosings.push(')'); break;
                case '[': expectedClosings.push(']'); break;
                case '{': expectedClosings.push('}'); break;
                case ')':
                case ']':
                case '}':
                    if (expectedClosings.isEmpty() || expectedClosings.pop() != current) {
                        return false;
                    }
                    break;
                default: break;
            }
        }
        return expectedClosings.isEmpty();
    }

    public static void main(String[] args) {
        System.out.println(isBalanced("{a + [b * (c + d)]}"));
        System.out.println(isBalanced("([)]"));
    }
}
