"""
Main entry point for the tamar_experiment package.
"""

def main():
    """Main function that runs when the package is executed."""
    print("Hello from Anchors Experiment!")
    print("This is a modern Python project structure.")

def greet(name: str) -> str:
    """
    Greet someone by name.
    
    Args:
        name: The name of the person to greet
        
    Returns:
        A greeting message
    """
    return f"Hello, {name}!"

if __name__ == "__main__":
    main()
