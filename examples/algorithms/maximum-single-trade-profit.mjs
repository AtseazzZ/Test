// Returns the best nonnegative profit from buying once before selling.
export function maximumSingleTradeProfit(prices) {
    let lowestPrice = Infinity;
    let bestProfit = 0;

    for (const price of prices) {
        bestProfit = Math.max(bestProfit, price - lowestPrice);
        lowestPrice = Math.min(lowestPrice, price);
    }
    return bestProfit;
}

if (import.meta.main) {
    console.log(maximumSingleTradeProfit([7, 1, 5, 3, 6, 4])); // 5
}
