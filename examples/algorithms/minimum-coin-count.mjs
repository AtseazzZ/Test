// Finds the fewest coins needed to make the amount, or returns -1.
export function minimumCoinCount(coins, amount) {
    if (!Number.isSafeInteger(amount) || amount < 0) {
        throw new RangeError("Amount must be a nonnegative integer");
    }
    for (const coin of coins) {
        if (!Number.isSafeInteger(coin) || coin <= 0) {
            throw new RangeError("Coins must be positive integers");
        }
    }

    const minimum = Array(amount + 1).fill(Infinity);
    minimum[0] = 0;
    for (let total = 1; total <= amount; total++) {
        for (const coin of coins) {
            if (coin <= total) {
                minimum[total] = Math.min(minimum[total], minimum[total - coin] + 1);
            }
        }
    }
    return Number.isFinite(minimum[amount]) ? minimum[amount] : -1;
}

if (import.meta.main) {
    console.log(minimumCoinCount([1, 3, 4], 6)); // 2
}
