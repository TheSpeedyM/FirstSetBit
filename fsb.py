def decimal_to_binary(decimal_input):
    if decimal_input == 0:
        return "0"
    binary_str = ""
    temp_val = abs(decimal_input)
    while temp_val > 0:
        remainder = temp_val % 2
        binary_str = str(remainder) + binary_str
        temp_val = temp_val // 2
    return binary_str

def main():
    try:
        user_val = int(input("Enter a decimal number: "))
        
        if user_val == 0:
            print("Binary: 0\nNo set bits found.")
            return

        binary_val = decimal_to_binary(user_val)

        rightmost_bit_value = user_val & -user_val
     
        position = rightmost_bit_value.bit_length()

        print(f"\n--- Bit Analysis ---")
        print(f"Decimal:         {user_val}")
        print(f"Binary:          {binary_val}")
        print(f"Rightmost Value: {rightmost_bit_value}")
        print(f"Bit Position:    {position}")

    except ValueError:
        print("Invalid input! Please enter a whole number.")

if __name__ == "__main__":
    main()