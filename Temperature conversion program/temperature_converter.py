def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit"""
    return (celsius * 9/5) + 32

def celsius_to_kelvin(celsius):
    """Convert Celsius to Kelvin"""
    return celsius + 273.15

def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius"""
    return (fahrenheit - 32) * 5/9

def fahrenheit_to_kelvin(fahrenheit):
    """Convert Fahrenheit to Kelvin"""
    return (fahrenheit - 32) * 5/9 + 273.15

def kelvin_to_celsius(kelvin):
    """Convert Kelvin to Celsius"""
    return kelvin - 273.15

def kelvin_to_fahrenheit(kelvin):
    """Convert Kelvin to Fahrenheit"""
    return (kelvin - 273.15) * 9/5 + 32

def convert_temperature(temp_value, unit):
    """
    Convert temperature from one unit to all other units
    
    Args:
        temp_value (float): The temperature value
        unit (str): The unit of the input temperature (C, F, or K)
    
    Returns:
        dict: A dictionary containing conversions to all three units
    """
    unit = unit.upper()
    
    if unit == 'C':
        return {
            'Celsius': temp_value,
            'Fahrenheit': celsius_to_fahrenheit(temp_value),
            'Kelvin': celsius_to_kelvin(temp_value)
        }
    elif unit == 'F':
        return {
            'Celsius': fahrenheit_to_celsius(temp_value),
            'Fahrenheit': temp_value,
            'Kelvin': fahrenheit_to_kelvin(temp_value)
        }
    elif unit == 'K':
        return {
            'Celsius': kelvin_to_celsius(temp_value),
            'Fahrenheit': kelvin_to_fahrenheit(temp_value),
            'Kelvin': temp_value
        }
    else:
        return None

def display_result(temp_value, input_unit, conversions):
    """Display the temperature conversion results in a formatted way"""
    print("\n" + "="*50)
    print("       TEMPERATURE CONVERSION RESULTS")
    print("="*50)
    
    input_unit_names = {'C': 'Celsius', 'F': 'Fahrenheit', 'K': 'Kelvin'}
    print(f"\nInput Temperature: {temp_value}° {input_unit_names[input_unit.upper()]}")
    print("\nConverted Values:")
    print("-" * 50)
    
    for unit, value in conversions.items():
        print(f"  {unit:12} : {value:10.2f}°")
    
    print("="*50 + "\n")

def main():
    """Main function to run the temperature converter"""
    print("\n" + "="*50)
    print("     TEMPERATURE CONVERSION PROGRAM")
    print("="*50)
    print("\nSupported units: Celsius (C), Fahrenheit (F), Kelvin (K)")
    print("-" * 50)
    
    while True:
        try:
            # Get temperature value from user
            temp_value = float(input("\nEnter temperature value: "))
            
            # Get unit from user
            unit = input("Enter unit (C/F/K): ")
            
            # Validate unit
            if unit.upper() not in ['C', 'F', 'K']:
                print("❌ Invalid unit! Please enter C, F, or K.")
                continue
            
            # Validate Kelvin (cannot be negative)
            if unit.upper() == 'K' and temp_value < 0:
                print("❌ Kelvin temperature cannot be negative!")
                continue
            
            # Perform conversion
            conversions = convert_temperature(temp_value, unit)
            
            # Display results
            display_result(temp_value, unit, conversions)
            
            # Ask if user wants to convert another temperature
            another = input("Do you want to convert another temperature? (yes/no): ")
            if another.lower() not in ['yes', 'y']:
                print("\nThank you for using the Temperature Converter! 👋\n")
                break
        
        except ValueError:
            print("❌ Invalid input! Please enter a valid number for temperature.")

if __name__ == "__main__":
    main()
