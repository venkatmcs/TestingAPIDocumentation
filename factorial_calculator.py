#!/usr/bin/env python3
"""
Factorial Calculator

This program calculates the factorial of a given number.
Factorial of n (n!) is the product of all positive integers less than or equal to n.
For example: 5! = 5 × 4 × 3 × 2 × 1 = 120
"""

import sys


def factorial_iterative(n):
    """
    Calculate factorial using iterative approach.
    
    Args:
        n (int): Non-negative integer
        
    Returns:
        int: Factorial of n
        
    Raises:
        ValueError: If n is negative
    """
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    
    if n == 0 or n == 1:
        return 1
    
    result = 1
    for i in range(2, n + 1):
        result *= i
    
    return result


def factorial_recursive(n):
    """
    Calculate factorial using recursive approach.
    
    Args:
        n (int): Non-negative integer
        
    Returns:
        int: Factorial of n
        
    Raises:
        ValueError: If n is negative
    """
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    
    if n == 0 or n == 1:
        return 1
    
    return n * factorial_recursive(n - 1)


def main():
    """Main function to run the factorial calculator."""
    print("🧮 Factorial Calculator")
    print("=" * 30)
    
    while True:
        try:
            # Get input from user
            user_input = input("\nEnter a non-negative integer (or 'quit' to exit): ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("👋 Goodbye!")
                break
            
            # Convert to integer
            number = int(user_input)
            
            # Calculate factorial using both methods
            result_iterative = factorial_iterative(number)
            result_recursive = factorial_recursive(number)
            
            # Display results
            print(f"\n✅ Results for {number}!")
            print(f"   Iterative method: {result_iterative:,}")
            print(f"   Recursive method: {result_recursive:,}")
            
            # Show calculation steps for small numbers
            if number <= 10:
                steps = " × ".join(str(i) for i in range(1, number + 1)) if number > 0 else "1"
                print(f"   Calculation: {steps} = {result_iterative:,}")
            
        except ValueError as e:
            if "invalid literal" in str(e):
                print("❌ Error: Please enter a valid integer.")
            else:
                print(f"❌ Error: {e}")
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ Unexpected error: {e}")


if __name__ == "__main__":
    # If a number is provided as command line argument
    if len(sys.argv) > 1:
        try:
            number = int(sys.argv[1])
            result = factorial_iterative(number)
            print(f"Factorial of {number} is {result:,}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"Error: Please provide a valid non-negative integer. {e}")
    else:
        main()
