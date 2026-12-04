// Computes the product of all other entries in two passes.
export function productExceptSelf(values) {
    const products = Array(values.length);
    let prefix = 1;
    let suffix = 1;

    for (let index = 0; index < values.length; index++) {
        products[index] = prefix;
        prefix *= values[index];
    }
    for (let index = values.length - 1; index >= 0; index--) {
        products[index] *= suffix;
        suffix *= values[index];
    }
    return products;
}

if (import.meta.main) {
    console.log(productExceptSelf([1, 2, 3, 4])); // [24, 12, 8, 6]
}
