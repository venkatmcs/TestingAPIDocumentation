"""
String Reverse API Implementation in Python
This file demonstrates how to implement the string reverse functionality
"""

def reverse_string(input_str):
    """
    Reverses a given string
    
    Args:
        input_str (str): The string to reverse
        
    Returns:
        dict: Dictionary containing original string, reversed string, and length
        
    Raises:
        TypeError: If input is not a string
    """
    if not isinstance(input_str, str):
        raise TypeError('Input must be a string')
    
    # Reverse the string using slicing
    reversed_str = input_str[::-1]
    
    return {
        'original': input_str,
        'reversed': reversed_str,
        'length': len(input_str)
    }

def reverse_string_loop(input_str):
    """
    Alternative implementation using a loop
    
    Args:
        input_str (str): The string to reverse
        
    Returns:
        dict: Dictionary containing original string, reversed string, and length
    """
    if not isinstance(input_str, str):
        raise TypeError('Input must be a string')
    
    reversed_str = ''
    for char in input_str:
        reversed_str = char + reversed_str
    
    return {
        'original': input_str,
        'reversed': reversed_str,
        'length': len(input_str)
    }

def reverse_string_builtin(input_str):
    """
    Implementation using built-in reversed() function
    
    Args:
        input_str (str): The string to reverse
        
    Returns:
        dict: Dictionary containing original string, reversed string, and length
    """
    if not isinstance(input_str, str):
        raise TypeError('Input must be a string')
    
    reversed_str = ''.join(reversed(input_str))
    
    return {
        'original': input_str,
        'reversed': reversed_str,
        'length': len(input_str)
    }

# Flask route handler example
def handle_reverse_string_request():
    """
    Flask route handler for the reverse string API
    """
    from flask import request, jsonify
    
    try:
        data = request.get_json()
        
        if not data or 'input' not in data:
            return jsonify({
                'error': 'Invalid input',
                'message': 'Input string is required'
            }), 400
        
        input_str = data['input']
        result = reverse_string(input_str)
        
        return jsonify(result), 200
        
    except TypeError as e:
        return jsonify({
            'error': 'Invalid input',
            'message': str(e)
        }), 400
    except Exception as e:
        return jsonify({
            'error': 'Server error',
            'message': str(e)
        }), 500

# Example usage and testing
if __name__ == '__main__':
    print('Examples of string reversal:')
    
    test_strings = [
        'Hello World',
        'Python',
        '12345',
        '',
        'A man a plan a canal Panama',
        'racecar'
    ]
    
    for test_str in test_strings:
        result = reverse_string(test_str)
        print(f"Original: '{result['original']}' -> Reversed: '{result['reversed']}' (Length: {result['length']})")
    
    # Test palindrome detection
    def is_palindrome(s):
        """Check if a string is a palindrome"""
        result = reverse_string(s.lower().replace(' ', ''))
        return result['original'] == result['reversed']
    
    print('\nPalindrome tests:')
    palindrome_tests = ['racecar', 'A man a plan a canal Panama', 'hello', 'madam']
    for test in palindrome_tests:
        print(f"'{test}' is palindrome: {is_palindrome(test)}")
