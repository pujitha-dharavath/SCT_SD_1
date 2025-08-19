
def convert_temperature(value, from_scale, to_scale):
    """Convert temperature from one scale to another."""
    # Step 1: Normalize to Celsius
    if from_scale == "C":
        celsius = value
    elif from_scale == "F":
        celsius = (value - 32) * 5 / 9
    elif from_scale == "K":
        celsius = value - 273.15
    else:
        return None, "❌ Invalid source scale!"

    # Step 2: Convert from Celsius to target
    if to_scale == "C":
        return celsius, f"{celsius:.2f} °C"
    elif to_scale == "F":
        fahrenheit = (celsius * 9 / 5) + 32
        return fahrenheit, f"{fahrenheit:.2f} °F"
    elif to_scale == "K":
        kelvin = celsius + 273.15
        return kelvin, f"{kelvin:.2f} K"
    else:
        return None, "❌ Invalid target scale!"


def main():
    print("🌡️ Temperature Converter")
    print("Supported scales: C (Celsius), F (Fahrenheit), K (Kelvin)")
    print("------------------------------------------------------")

    try:
        # Input section
        value = float(input("Enter temperature value: "))
        from_scale = input("Convert from (C/F/K): ").upper()
        to_scale = input("Convert to (C/F/K): ").upper()

        # Conversion
        result, message = convert_temperature(value, from_scale, to_scale)

        # Output section
        if result is not None:
            print(f"✅ Converted: {message}")
        else:
            print(message)

    except ValueError:
        print("❌ Please enter a valid numeric value!")


# Run the program
if __name__ == "__main__":
    main()
