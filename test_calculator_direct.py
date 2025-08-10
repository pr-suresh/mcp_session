#!/usr/bin/env python3
"""Direct testing of the calculator tool without MCP"""

from simple_tools import SimpleTools

def test_calculator_direct():
    """Test the calculator tool directly"""
    print("=" * 60)
    print("Testing Calculator Tool - Direct Method")
    print("=" * 60)
    
    tools = SimpleTools()
    
    # Test cases covering various scenarios
    test_cases = [
        # Basic arithmetic
        "2 + 2",
        "10 - 3", 
        "5 * 4",
        "15 / 3",
        
        # Order of operations
        "2 + 3 * 4",
        "(2 + 3) * 4",
        "2 * (3 + 4)",
        
        # Exponentiation
        "2 ** 3",
        "3 ** 2",
        "2 ** 8",
        
        # Decimal numbers
        "3.14 * 2",
        "10.5 / 2.5",
        "1.5 + 2.7",
        
        # Complex expressions
        "(10 + 5) * 2 - 8",
        "100 / (2 + 3) ** 2",
        "2 ** 3 + 3 ** 2",
        
        # Edge cases
        "0 + 0",
        "1 * 1",
        "0 * 100",
        
        # Error cases
        "10 / 0",  # Division by zero
        "2 + abc",  # Invalid expression
        "print('hello')",  # Unsafe expression
    ]
    
    for i, expression in enumerate(test_cases, 1):
        print(f"\nTest {i:2d}: {expression}")
        result = tools.calculate(expression)
        print(f"         Result: {result}")
    
    print("\n" + "=" * 60)
    print("Direct testing completed!")
    print("=" * 60)

if __name__ == "__main__":
    test_calculator_direct()
