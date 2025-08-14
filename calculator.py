#!/usr/bin/env python3
"""
Command-Line Calculator
Supports basic arithmetic operations: +, -, *, /, %, ** (power)
"""

import sys
import re
import math

class Calculator:
    def __init__(self):
        self.history = []
    
    def evaluate(self, expression):
        """Safely evaluate a mathematical expression"""
        try:
            # Remove whitespace
            expression = expression.replace(' ', '')
            
            # Check for valid characters (numbers, operators, parentheses, decimal points)
            if not re.match(r'^[0-9+\-*/().%^]+$', expression):
                # Allow 'x' as multiplication operator
                expression = expression.replace('x', '*').replace('X', '*')
                # Allow '^' as power operator
                expression = expression.replace('^', '**')
                
                # Recheck after replacements
                if not re.match(r'^[0-9+\-*/().%*]+$', expression):
                    raise ValueError("Invalid characters in expression")
            
            # Replace ^ with ** for power operations
            expression = expression.replace('^', '**')
            
            # Evaluate the expression
            result = eval(expression)
            
            # Store in history
            self.history.append(f"{expression} = {result}")
            
            return result
            
        except ZeroDivisionError:
            return "Error: Division by zero"
        except ValueError as e:
            return f"Error: Invalid expression - {str(e)}"
        except Exception as e:
            return f"Error: {str(e)}"
    
    def show_history(self):
        """Display calculation history"""
        if not self.history:
            print("No calculations in history.")
            return
        
        print("\n--- Calculation History ---")
        for i, calc in enumerate(self.history[-10:], 1):  # Show last 10
            print(f"{i}. {calc}")
        print()
    
    def clear_history(self):
        """Clear calculation history"""
        self.history.clear()
        print("History cleared.")
    
    def show_help(self):
        """Display help information"""
        help_text = """
Command-Line Calculator Help
============================

Supported Operations:
  +     Addition          (e.g., 5 + 3)
  -     Subtraction       (e.g., 10 - 4)
  *     Multiplication    (e.g., 6 * 7)
  x     Multiplication    (e.g., 6 x 7)
  /     Division          (e.g., 15 / 3)
  %     Modulo           (e.g., 17 % 5)
  **    Power            (e.g., 2 ** 3)
  ^     Power            (e.g., 2 ^ 3)
  ()    Parentheses      (e.g., (2 + 3) * 4)

Special Commands:
  help      Show this help message
  history   Show calculation history
  clear     Clear calculation history
  quit      Exit the calculator
  exit      Exit the calculator

Examples:
  > 2 + 3 * 4
  14
  > (10 + 5) / 3
  5.0
  > 2 ** 8
  256
  > sqrt(16)  [Not supported - use 16 ** 0.5]
  > 16 ** 0.5
  4.0
"""
        print(help_text)

def main():
    """Main calculator loop"""
    calc = Calculator()
    print("Command-Line Calculator")
    print("Type 'help' for instructions, 'quit' or 'exit' to quit")
    print("-" * 50)
    
    while True:
        try:
            # Get user input
            user_input = input("> ").strip()
            
            # Handle empty input
            if not user_input:
                continue
            
            # Handle special commands
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("Goodbye!")
                break
            elif user_input.lower() in ['help', 'h']:
                calc.show_help()
                continue
            elif user_input.lower() in ['history', 'hist']:
                calc.show_history()
                continue
            elif user_input.lower() in ['clear', 'c']:
                calc.clear_history()
                continue
            
            # Evaluate mathematical expression
            result = calc.evaluate(user_input)
            print(f"{result}")
            
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except EOFError:
            print("\nGoodbye!")
            break

if __name__ == "__main__":
    main()