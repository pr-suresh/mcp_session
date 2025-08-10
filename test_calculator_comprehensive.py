#!/usr/bin/env python3
"""
Comprehensive Calculator Tool Testing Script

This script provides multiple ways to test your MCP calculator tool:
1. Direct testing (SimpleTools class)
2. Manual testing interface
3. Automated test suite
"""

import sys
from simple_tools import SimpleTools

def run_basic_tests():
    """Run a comprehensive test suite"""
    print("=" * 70)
    print("🧮 CALCULATOR TOOL - COMPREHENSIVE TEST SUITE")
    print("=" * 70)
    
    tools = SimpleTools()
    
    test_cases = [
        # Category: Basic Arithmetic
        ("Basic Arithmetic", [
            "2 + 2",
            "10 - 3", 
            "5 * 4",
            "15 / 3",
            "7 + 8 - 3",
        ]),
        
        # Category: Order of Operations
        ("Order of Operations", [
            "2 + 3 * 4",
            "(2 + 3) * 4",
            "2 * (3 + 4)",
            "10 - 2 * 3",
            "(10 - 2) * 3",
        ]),
        
        # Category: Exponentiation
        ("Exponentiation", [
            "2 ** 3",
            "3 ** 2",
            "2 ** 8",
            "5 ** 0",
            "1 ** 100",
        ]),
        
        # Category: Decimal Numbers
        ("Decimal Operations", [
            "3.14 * 2",
            "10.5 / 2.5",
            "1.5 + 2.7",
            "0.1 + 0.2",
            "9.99 - 0.01",
        ]),
        
        # Category: Complex Expressions
        ("Complex Expressions", [
            "(10 + 5) * 2 - 8",
            "100 / (2 + 3) ** 2",
            "2 ** 3 + 3 ** 2",
            "(1 + 2) * (3 + 4)",
            "((2 + 3) * 4) / 5",
        ]),
        
        # Category: Edge Cases
        ("Edge Cases", [
            "0 + 0",
            "1 * 1",
            "0 * 100",
            "100 * 0",
            "1 / 1",
        ]),
        
        # Category: Error Handling
        ("Error Cases", [
            "10 / 0",
            "2 + abc",
            "print('hello')",
            "import os",
            "5 + ",
        ]),
    ]
    
    total_tests = 0
    passed_tests = 0
    
    for category, expressions in test_cases:
        print(f"\n📂 {category}")
        print("-" * 50)
        
        for expression in expressions:
            total_tests += 1
            result = tools.calculate(expression)
            
            # Determine if test passed (no error or expected error)
            is_error = result.startswith("Error:")
            expected_error = category == "Error Cases"
            
            if (is_error and expected_error) or (not is_error and not expected_error):
                status = "✅ PASS"
                passed_tests += 1
            else:
                status = "❌ FAIL"
            
            print(f"   {expression:20} → {result:15} {status}")
    
    print("\n" + "=" * 70)
    print(f"📊 TEST SUMMARY: {passed_tests}/{total_tests} tests passed ({passed_tests/total_tests*100:.1f}%)")
    print("=" * 70)
    
    return passed_tests == total_tests

def interactive_calculator():
    """Interactive calculator mode"""
    print("=" * 50)
    print("🧮 INTERACTIVE CALCULATOR MODE")
    print("=" * 50)
    print("Enter mathematical expressions to test the calculator.")
    print("Type 'quit', 'exit', or press Ctrl+C to stop.")
    print("-" * 50)
    
    tools = SimpleTools()
    
    while True:
        try:
            expression = input("\nCalculator> ").strip()
            
            if expression.lower() in ['quit', 'exit', 'q']:
                print("Goodbye! 👋")
                break
            
            if not expression:
                continue
                
            result = tools.calculate(expression)
            print(f"Result: {result}")
            
        except KeyboardInterrupt:
            print("\n\nGoodbye! 👋")
            break
        except Exception as e:
            print(f"Error: {e}")

def demo_calculator():
    """Show a demo of calculator capabilities"""
    print("=" * 50)
    print("🎯 CALCULATOR DEMO")
    print("=" * 50)
    
    tools = SimpleTools()
    
    demos = [
        ("Simple addition", "25 + 17"),
        ("Order of operations", "2 + 3 * 4"),
        ("With parentheses", "(2 + 3) * 4"),  
        ("Exponentiation", "2 ** 10"),
        ("Complex expression", "(15 + 5) * 3 / 4"),
        ("Decimal numbers", "3.14159 * 2"),
        ("Error handling", "10 / 0"),
    ]
    
    for description, expression in demos:
        result = tools.calculate(expression)
        print(f"{description:20} | {expression:15} = {result}")
    
    print("=" * 50)

def main():
    """Main menu"""
    if len(sys.argv) > 1:
        mode = sys.argv[1].lower()
    else:
        print("🧮 Calculator Tool Testing Options:")
        print("1. demo      - Quick demonstration")
        print("2. test      - Run full test suite") 
        print("3. interactive - Interactive calculator")
        print()
        choice = input("Select mode (1/2/3 or demo/test/interactive): ").strip().lower()
        
        if choice in ['1', 'demo']:
            mode = 'demo'
        elif choice in ['2', 'test']:
            mode = 'test'
        elif choice in ['3', 'interactive']:
            mode = 'interactive'
        else:
            mode = 'demo'
    
    if mode == 'demo':
        demo_calculator()
    elif mode == 'test':
        success = run_basic_tests()
        sys.exit(0 if success else 1)
    elif mode == 'interactive':
        interactive_calculator()
    else:
        print(f"Unknown mode: {mode}")
        print("Valid modes: demo, test, interactive")
        sys.exit(1)

if __name__ == "__main__":
    main()
