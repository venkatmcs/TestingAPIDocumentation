/**
 * Factorial Calculator - JavaScript Version
 * 
 * This program calculates the factorial of a given number.
 * Factorial of n (n!) is the product of all positive integers less than or equal to n.
 * For example: 5! = 5 × 4 × 3 × 2 × 1 = 120
 */

/**
 * Calculate factorial using iterative approach
 * @param {number} n - Non-negative integer
 * @returns {number} Factorial of n
 * @throws {Error} If n is negative
 */
function factorialIterative(n) {
    if (n < 0) {
        throw new Error("Factorial is not defined for negative numbers");
    }
    
    if (n === 0 || n === 1) {
        return 1;
    }
    
    let result = 1;
    for (let i = 2; i <= n; i++) {
        result *= i;
    }
    
    return result;
}

/**
 * Calculate factorial using recursive approach
 * @param {number} n - Non-negative integer
 * @returns {number} Factorial of n
 * @throws {Error} If n is negative
 */
function factorialRecursive(n) {
    if (n < 0) {
        throw new Error("Factorial is not defined for negative numbers");
    }
    
    if (n === 0 || n === 1) {
        return 1;
    }
    
    return n * factorialRecursive(n - 1);
}

/**
 * Calculate factorial using BigInt for large numbers
 * @param {number} n - Non-negative integer
 * @returns {BigInt} Factorial of n as BigInt
 * @throws {Error} If n is negative
 */
function factorialBigInt(n) {
    if (n < 0) {
        throw new Error("Factorial is not defined for negative numbers");
    }
    
    if (n === 0 || n === 1) {
        return BigInt(1);
    }
    
    let result = BigInt(1);
    for (let i = 2; i <= n; i++) {
        result *= BigInt(i);
    }
    
    return result;
}

/**
 * Format number with commas for better readability
 * @param {number|BigInt} num - Number to format
 * @returns {string} Formatted number string
 */
function formatNumber(num) {
    return num.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ",");
}

/**
 * Main function for Node.js command line usage
 */
function main() {
    const args = process.argv.slice(2);
    
    if (args.length === 0) {
        console.log("🧮 Factorial Calculator (JavaScript)");
        console.log("Usage: node factorial_calculator.js <number>");
        console.log("Example: node factorial_calculator.js 5");
        return;
    }
    
    try {
        const number = parseInt(args[0]);
        
        if (isNaN(number)) {
            throw new Error("Please provide a valid integer");
        }
        
        // Use BigInt for large numbers (> 20)
        if (number > 20) {
            const result = factorialBigInt(number);
            console.log(`Factorial of ${number} is ${formatNumber(result)}`);
        } else {
            const resultIterative = factorialIterative(number);
            const resultRecursive = factorialRecursive(number);
            
            console.log(`✅ Results for ${number}!`);
            console.log(`   Iterative method: ${formatNumber(resultIterative)}`);
            console.log(`   Recursive method: ${formatNumber(resultRecursive)}`);
            
            // Show calculation steps for small numbers
            if (number <= 10) {
                const steps = number > 0 ? 
                    Array.from({length: number}, (_, i) => i + 1).join(" × ") : 
                    "1";
                console.log(`   Calculation: ${steps} = ${formatNumber(resultIterative)}`);
            }
        }
        
    } catch (error) {
        console.error(`❌ Error: ${error.message}`);
    }
}

// Export functions for use in other modules
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        factorialIterative,
        factorialRecursive,
        factorialBigInt,
        formatNumber
    };
}

// Run main function if this file is executed directly
if (require.main === module) {
    main();
}
