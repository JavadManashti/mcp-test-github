"""
Simple Python application for MCP code review demonstration
"""

def calculate_sum(a, b):
    """Calculate the sum of two numbers"""
    return a + b

def calculate_product(a, b):
    """Calculate the product of two numbers"""
    return a * b

def calculate_division(a, b):
    """Calculate the division of two numbers"""
    # Bug intentionally added for code review demonstration
    return a / b

def main():
    """Main function"""
    x = 10
    y = 5
    
    print(f"Sum: {calculate_sum(x, y)}")
    print(f"Product: {calculate_product(x, y)}")
    print(f"Division: {calculate_division(x, y)}")

if __name__ == "__main__":
    main()
