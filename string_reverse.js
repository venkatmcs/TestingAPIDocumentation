/**
 * String Reverse API Implementation
 * This file demonstrates how to implement the string reverse functionality
 */

/**
 * Reverses a given string
 * @param {string} input - The string to reverse
 * @returns {object} - Object containing original string, reversed string, and length
 */
function reverseString(input) {
    // Validate input
    if (typeof input !== 'string') {
        throw new Error('Input must be a string');
    }
    
    if (input.length === 0) {
        return {
            original: input,
            reversed: input,
            length: 0
        };
    }
    
    // Reverse the string using built-in methods
    const reversed = input.split('').reverse().join('');
    
    return {
        original: input,
        reversed: reversed,
        length: input.length
    };
}

/**
 * Alternative implementation using a loop (more efficient for very long strings)
 * @param {string} input - The string to reverse
 * @returns {object} - Object containing original string, reversed string, and length
 */
function reverseStringLoop(input) {
    if (typeof input !== 'string') {
        throw new Error('Input must be a string');
    }
    
    let reversed = '';
    for (let i = input.length - 1; i >= 0; i--) {
        reversed += input[i];
    }
    
    return {
        original: input,
        reversed: reversed,
        length: input.length
    };
}

/**
 * Express.js route handler for the reverse string API
 */
function handleReverseStringRequest(req, res) {
    try {
        const { input } = req.body;
        
        // Validate request
        if (!input && input !== '') {
            return res.status(400).json({
                error: 'Invalid input',
                message: 'Input string is required'
            });
        }
        
        // Process the string reversal
        const result = reverseString(input);
        
        // Return successful response
        res.status(200).json(result);
        
    } catch (error) {
        res.status(400).json({
            error: 'Invalid input',
            message: error.message
        });
    }
}

// Example usage
console.log('Examples of string reversal:');
console.log(reverseString('Hello World'));
console.log(reverseString('JavaScript'));
console.log(reverseString('12345'));
console.log(reverseString(''));

// Export functions for use in other modules
if (typeof module !== 'undefined' && module.exports) {
    module.exports = {
        reverseString,
        reverseStringLoop,
        handleReverseStringRequest
    };
}
