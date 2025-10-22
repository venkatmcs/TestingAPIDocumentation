# String Reverse API Documentation

This repository contains API documentation and implementation examples for string reversal functionality.

## Overview

The String Reverse API provides a simple endpoint to reverse any input string and return detailed information about the operation.

## API Endpoint

### POST /string/reverse

Reverses the provided input string.

**Request Body:**
```json
{
    "input": "Hello World"
}
```

**Success Response (200):**
```json
{
    "original": "Hello World",
    "reversed": "dlroW olleH",
    "length": 11
}
```

**Error Response (400):**
```json
{
    "error": "Invalid input",
    "message": "Input string is required"
}
```

## Implementation Examples

This repository includes implementation examples in multiple programming languages:

### JavaScript (`string_reverse.js`)
- Basic string reversal using `split()`, `reverse()`, and `join()`
- Loop-based implementation for better performance with very long strings
- Express.js route handler example
- Input validation and error handling

### Python (`string_reverse.py`)
- String slicing implementation (`[::-1]`)
- Loop-based implementation
- Built-in `reversed()` function implementation
- Flask route handler example
- Palindrome detection utility

## Features

- ✅ Multiple implementation approaches
- ✅ Input validation and error handling
- ✅ Consistent API response format
- ✅ Support for empty strings
- ✅ Length calculation
- ✅ Framework integration examples (Express.js, Flask)

## Usage Examples

### JavaScript
```javascript
const result = reverseString("Hello World");
console.log(result);
// Output: { original: "Hello World", reversed: "dlroW olleH", length: 11 }
```

### Python
```python
result = reverse_string("Hello World")
print(result)
# Output: {'original': 'Hello World', 'reversed': 'dlroW olleH', 'length': 11}
```

## Testing

Both implementations include example usage and test cases. Run the files directly to see the examples in action:

```bash
# JavaScript
node string_reverse.js

# Python
python string_reverse.py
```

## API Blueprint

The complete API documentation is available in `apiary.apib` format, which can be used with API Blueprint tools for documentation generation and mock server creation.

## Error Handling

The API handles various error scenarios:
- Missing input parameter
- Invalid input types
- Server errors

All errors return appropriate HTTP status codes and descriptive error messages.
