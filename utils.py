# Optional: helper functions for input validation, formatting

def validate_input(temp_str):
    try:
        return float(temp_str)
    except ValueError:
        return None

def get_conversion_choice():
    while True:
        print("\nChoose the conversion direction:")
        print("1. Celsius to Fahrenheit (Enter '1' or 'C')")
        print("2. Fahrenheit to Celsius (Enter '2' or 'F')")
        choice = input("Your choice: ").strip().upper()

        if choice in ['1', 'C']:
            return 'C'
        elif choice in ['2', 'F']:
            return 'F'
        else:
            print("\033[91mInvalid choice. Please enter '1'/'C' or '2'/'F'.\033[0m") # Red text for error
