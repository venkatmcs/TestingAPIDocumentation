# 🧮 Factorial Calculator

A comprehensive factorial calculator implementation in multiple programming languages with both command-line and web interfaces.

## What is a Factorial?

The factorial of a non-negative integer `n`, denoted by `n!`, is the product of all positive integers less than or equal to `n`.

**Formula:** `n! = n × (n-1) × (n-2) × ... × 2 × 1`

**Examples:**
- `0! = 1` (by definition)
- `1! = 1`
- `5! = 5 × 4 × 3 × 2 × 1 = 120`
- `10! = 3,628,800`

## Available Implementations

### 1. Python Version (`factorial_calculator.py`)

**Features:**
- Interactive command-line interface
- Both iterative and recursive algorithms
- Command-line argument support
- Input validation and error handling
- Formatted output with thousands separators

**Usage:**

```bash
# Interactive mode
python3 factorial_calculator.py

# Command-line mode
python3 factorial_calculator.py 5
# Output: Factorial of 5 is 120

python3 factorial_calculator.py 10
# Output: Factorial of 10 is 3,628,800
```

**Interactive Example:**
```
🧮 Factorial Calculator
==============================

Enter a non-negative integer (or 'quit' to exit): 5

✅ Results for 5!
   Iterative method: 120
   Recursive method: 120
   Calculation: 1 × 2 × 3 × 4 × 5 = 120
```

### 2. JavaScript/Node.js Version (`factorial_calculator.js`)

**Features:**
- Command-line interface for Node.js
- BigInt support for large numbers
- Both iterative and recursive algorithms
- Module exports for use in other projects
- Automatic method selection based on number size

**Usage:**

```bash
# Command-line mode
node factorial_calculator.js 5
# Output: ✅ Results for 5!
#         Iterative method: 120
#         Recursive method: 120
#         Calculation: 1 × 2 × 3 × 4 × 5 = 120

node factorial_calculator.js 25
# Output: Factorial of 25 is 15,511,210,043,330,985,984,000,000
```

**Module Usage:**
```javascript
const { factorialIterative, factorialBigInt } = require('./factorial_calculator.js');

console.log(factorialIterative(5)); // 120
console.log(factorialBigInt(100)); // Very large number as BigInt
```

### 3. Web Version (`factorial_calculator.html`)

**Features:**
- Beautiful, responsive web interface
- Real-time calculation
- BigInt support for very large numbers
- Visual calculation steps for small numbers
- Error handling and input validation
- Interesting facts about large factorials

**Usage:**
1. Open `factorial_calculator.html` in any modern web browser
2. Enter a number in the input field
3. Click "Calculate Factorial" or press Enter
4. View the results with detailed information

**Web Interface Features:**
- 🎨 Modern, gradient design
- 📱 Mobile-responsive layout
- ⚡ Instant calculations
- 🔢 Support for numbers up to 1000
- ✨ Smooth animations and transitions
- 📊 Calculation breakdown for small numbers
- 🎯 Automatic input focus and keyboard shortcuts

## Algorithm Implementations

### Iterative Approach
```python
def factorial_iterative(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
```

### Recursive Approach
```python
def factorial_recursive(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    return n * factorial_recursive(n - 1)
```

## Performance Considerations

- **Iterative Method**: More memory efficient, faster for large numbers
- **Recursive Method**: More intuitive but limited by stack size
- **BigInt Support**: JavaScript version uses BigInt for numbers > 20 to handle very large results
- **Web Version**: Limits input to 1000 to prevent browser freezing

## Example Results

| Input | Result |
|-------|--------|
| 0! | 1 |
| 1! | 1 |
| 5! | 120 |
| 10! | 3,628,800 |
| 15! | 1,307,674,368,000 |
| 20! | 2,432,902,008,176,640,000 |

## Error Handling

All implementations include comprehensive error handling for:
- Negative numbers (factorial undefined)
- Non-integer inputs
- Very large numbers (where applicable)
- Invalid input formats

## Requirements

- **Python**: Python 3.6 or higher
- **JavaScript**: Node.js 12 or higher (for command-line version)
- **Web**: Any modern web browser with JavaScript enabled

## Quick Start

1. **Try the Python version:**
   ```bash
   python3 factorial_calculator.py 7
   ```

2. **Try the JavaScript version:**
   ```bash
   node factorial_calculator.js 7
   ```

3. **Try the web version:**
   Open `factorial_calculator.html` in your browser and enter `7`

All should output that `7! = 5,040`!

## Mathematical Properties

- `0! = 1` by mathematical convention
- `n! = n × (n-1)!` (recursive definition)
- Factorials grow very quickly (faster than exponential)
- `n!` has approximately `n log n - n` digits for large `n`

Enjoy calculating factorials! 🎉
