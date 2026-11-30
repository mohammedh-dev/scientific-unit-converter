def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def mg_to_g(mg):
    return mg / 1000

def main():
    print("--- Lab & Scientific Unit Converter ---")
    print("1. Convert Temperature (Celsius to Fahrenheit)")
    print("2. Convert Mass (Milligrams to Grams)")
    
    choice = input("Select an option (1 or 2): ").strip()
    
    if choice == '1':
        try:
            c = float(input("Enter temperature in Celsius: "))
            f = celsius_to_fahrenheit(c)
            print(f"{c}°C is equal to {f:.2f}°F")
        except ValueError:
            print("Error: Please enter a valid number.")
            
    elif choice == '2':
        try:
            mg = float(input("Enter mass in milligrams (mg): "))
            g = mg_to_g(mg)
            print(f"{mg}mg is equal to {g}g")
        except ValueError:
            print("Error: Please enter a valid number.")
            
    else:
        print("Invalid selection. Please run the program again and choose 1 or 2.")

if __name__ == "__main__":
    main()