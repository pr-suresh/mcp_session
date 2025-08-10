"""Simple tools for MCP server - no external dependencies required"""

import random
import re
from typing import Optional


class SimpleTools:
    """Collection of simple utility tools for demonstration"""
    
    @staticmethod
    def reverse_text(text: str) -> str:
        """Reverse the given text"""
        return text[::-1]
    
    @staticmethod
    def count_words(text: str) -> dict:
        """Count words, characters, and lines in text"""
        words = len(text.split())
        chars = len(text)
        chars_no_spaces = len(text.replace(' ', '').replace('\n', '').replace('\t', ''))
        lines = len(text.splitlines())
        
        return {
            "words": words,
            "characters": chars,
            "characters_no_spaces": chars_no_spaces,
            "lines": lines
        }
    
    @staticmethod
    def calculate(expression: str) -> str:
        """
        Safely evaluate a mathematical expression.
        Supports: +, -, *, /, **, (), and basic math functions
        """
        # Remove whitespace
        expression = expression.replace(' ', '')
        
        # Basic validation - only allow numbers, operators, and parentheses
        if not re.match(r'^[\d\+\-\*/\.\(\)\^]+$', expression.replace('**', '^')):
            return "Error: Invalid expression. Only numbers and basic operators (+, -, *, /, **, ()) are allowed."
        
        try:
            # Replace ^ with ** for Python
            expression = expression.replace('^', '**')
            
            # Use eval with restricted namespace for safety
            allowed_names = {
                '__builtins__': {},
                'abs': abs,
                'round': round,
                'min': min,
                'max': max,
            }
            
            result = eval(expression, allowed_names)
            
            # Format the result nicely
            if isinstance(result, float) and result.is_integer():
                return str(int(result))
            else:
                return str(result)
                
        except ZeroDivisionError:
            return "Error: Division by zero"
        except Exception as e:
            return f"Error: Could not evaluate expression - {str(e)}"
    
    @staticmethod
    def get_random_joke() -> str:
        """Get a random programming joke"""
        jokes = [
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "Why do Java developers wear glasses? Because they don't C#!",
            "How many programmers does it take to change a light bulb? None, that's a hardware problem!",
            "Why did the programmer quit his job? Because he didn't get arrays!",
            "What's a programmer's favorite hangout place? Foo Bar!",
            "Why do programmers always mix up Christmas and Halloween? Because Oct 31 == Dec 25!",
            "What did the Java code say to the C code? You've got no class!",
            "Why did the developer go broke? Because he used up all his cache!",
            "What's the best thing about a Boolean? Even if you're wrong, you're only off by a bit!",
            "Why did the functions stop calling each other? Because they had constant arguments!",
            "What's a pirate's favorite programming language? R!",
            "Why couldn't the React component understand the joke? Because it didn't get the context!",
            "How do you comfort a JavaScript bug? You console it!",
            "Why did the Python programmer not respond? Because they were in def mode!",
            "What do you call a programmer from Finland? Nerdic!"
        ]
        return random.choice(jokes)
    
    @staticmethod
    def text_transform(text: str, operation: str) -> str:
        """
        Transform text with various operations
        Operations: upper, lower, title, capitalize, swapcase
        """
        operations = {
            'upper': text.upper,
            'lower': text.lower,
            'title': text.title,
            'capitalize': text.capitalize,
            'swapcase': text.swapcase
        }
        
        if operation not in operations:
            return f"Error: Unknown operation '{operation}'. Available: {', '.join(operations.keys())}"
        
        return operations[operation]()
    
    @staticmethod
    def generate_password(length: int = 12, include_symbols: bool = True) -> str:
        """Generate a random password"""
        import string
        
        if length < 4:
            return "Error: Password length must be at least 4 characters"
        if length > 100:
            return "Error: Password length must not exceed 100 characters"
        
        # Character sets
        lowercase = string.ascii_lowercase
        uppercase = string.ascii_uppercase
        digits = string.digits
        symbols = "!@#$%^&*()_+-=[]{}|;:,.<>?" if include_symbols else ""
        
        # Ensure at least one character from each set
        password = [
            random.choice(lowercase),
            random.choice(uppercase),
            random.choice(digits)
        ]
        
        if include_symbols and length >= 4:
            password.append(random.choice(symbols))
        
        # Fill the rest
        all_chars = lowercase + uppercase + digits + symbols
        remaining_length = length - len(password)
        password.extend(random.choices(all_chars, k=remaining_length))
        
        # Shuffle to avoid predictable patterns
        random.shuffle(password)
        
        return ''.join(password)