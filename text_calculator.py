import math
import numpy as np
import re

def calculate(expression):
    if not expression:
        return "No expression"
    
    # Store original for logging if needed
    orig_expr = expression
    expression = expression.lower().strip()
    
    # 1. Replace multi-word phrases with single operators/functions
    # First, handle square root and other 'of' phrases specifically to avoid confusion
    expression = expression.replace('square root of', 'sqrt(')
    expression = expression.replace('square root', 'sqrt(')
    
    # Handle 'square of' as power of 2
    expression = re.sub(r'square of ([\d\.]+)', r'(\1)**2', expression)
    
    # Other common phrases
    replacements = {
        'to the power of': '**',
        'power of': '**',
        'power': '**',
        'multiplied by': '*',
        'times': '*',
        'divided by': '/',
        'over': '/',
        'plus': '+',
        'minus': '-',
        'logarithm of': 'log(',
        'log of': 'log(',
        'factorial of': 'factorial(',
        'sine of': 'sin(',
        'cosine of': 'cos(',
        'tangent of': 'tan(',
        'arc sine of': 'asin(',
        'arc cosine of': 'acos(',
        'arc tangent of': 'atan(',
        'pi': 'math.pi',
        ' e ': ' math.e ',
    }
    
    for phrase, replacement in replacements.items():
        expression = expression.replace(phrase, replacement)

    # 2. Handle filler words and standalone 'to'
    # Remove 'the', 'a', 'an', 'is' (with spaces around to avoid partial matches)
    for filler in [' the ', ' a ', ' an ', ' is ']:
        expression = expression.replace(filler, ' ')
    
    # Map standalone 'to' to '**' (e.g., '2 to 3' -> '2**3')
    # Use word boundary to avoid matching 'tan' or 'atan'
    expression = re.sub(r'\bto\b', '**', expression)

    # 2. Handle 'X squared' or 'X square' -> 'X**2'
    expression = re.sub(r'([\d\.\)]+)\s*squared?', r'(\1)**2', expression)
    
    # 3. Add missing parentheses for functions if a number follows without '('
    expression = re.sub(r'(sqrt|log|sin|cos|tan|asin|acos|atan|factorial)\s*([\d\.]+)', r'\1(\2)', expression)
    
    # 3. Handle factorial as '!' if the user speaks it or types it
    # Python doesn't have an infix '!', so we replace 'x!' with 'factorial(x)'
    # This is tricky for complex expressions, but let's handle simple cases
    expression = re.sub(r'(\d+(\.\d+)?)!', r'factorial(\1)', expression)

    # 4. Close unclosed parentheses
    open_count = expression.count('(')
    close_count = expression.count(')')
    if open_count > close_count:
        expression += ')' * (open_count - close_count)

    # 5. Define allowed names for eval
    allowed_names = {
        'sqrt': math.sqrt,
        'log': math.log10,
        'ln': math.log,
        'sin': math.sin,
        'cos': math.cos,
        'tan': math.tan,
        'asin': math.asin,
        'acos': math.acos,
        'atan': math.atan,
        'factorial': math.factorial,
        'pi': math.pi,
        'e': math.e,
        'math': math,
        'np': np,
    }
    # Add other math functions automatically
    for k, v in math.__dict__.items():
        if not k.startswith("_") and k not in allowed_names:
            allowed_names[k] = v

    try:
        # Use decimal-like precision or just standard float
        result = eval(expression, {"__builtins__": None}, allowed_names)
        
        # Round if it's a float to avoid 0.0000000000000004
        if isinstance(result, (float, np.float64)):
            if abs(result - round(result)) < 1e-10:
                result = int(round(result))
            else:
                result = round(result, 6)
        
        return result
    except Exception as e:
        return f"Error: {str(e)} (Expr: {expression})"

def main():
    print("Text-based Scientific Calculator. Type 'exit' to quit.")
    while True:
        try:
            expr = input("Enter your mathematical expression: ")
            if expr.lower() in ["exit", "quit", "close", "stop"]:
                print("Goodbye!")
                break
            result = calculate(expr)
            print(f"Result: {result}")
        except EOFError:
            break
        except Exception as e:
            print(f"Unexpected error: {e}")

if __name__ == "__main__":
    main()
