from converter import celsius_to_fahrenheit, fahrenheit_to_celsius
from utils import validate_input, get_conversion_choice

class Colors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

def main():
    print(f"{Colors.HEADER}{Colors.BOLD}--- Welcome to the Temperature Converter ---{Colors.ENDC}")

    while True:
        choice = get_conversion_choice()

        while True:
            temp_input = input(f"\nEnter the temperature to convert: ")
            temperature = validate_input(temp_input)

            if temperature is not None:
                break
            else:
                print(f"{Colors.FAIL}Invalid input. Please enter a valid number.{Colors.ENDC}")

        if choice == 'C':
            # Convert Celsius to Fahrenheit
            converted_temp = celsius_to_fahrenheit(temperature)
            print(f"\n{Colors.OKGREEN}{temperature}°C is equal to {converted_temp:.2f}°F{Colors.ENDC}")
        elif choice == 'F':
            # Convert Fahrenheit to Celsius
            converted_temp = fahrenheit_to_celsius(temperature)
            print(f"\n{Colors.OKGREEN}{temperature}°F is equal to {converted_temp:.2f}°C{Colors.ENDC}")

        # Ask user if they want to do another conversion
        another = input(f"\n{Colors.WARNING}Do you want to perform another conversion? (yes/no): {Colors.ENDC}").strip().lower()
        if another not in ['yes', 'y']:
            print(f"\n{Colors.OKBLUE}Thank you for using the Temperature Converter! Goodbye!{Colors.ENDC}")
            break

if __name__ == "__main__":
    main()
