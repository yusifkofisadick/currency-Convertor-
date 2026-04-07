# Currency Converter from Cedis to Dollars and Pounds

# Conversion rates
DOLLAR_RATE = 10   # 1 GHS = 0.065 USD (example rate)
POUND_RATE = 14.58   # 1 GHS = 0.051 GBP (example rate)

# Function to convert to Dollars
def cedis_to_usd(cedis):
    return cedis * DOLLAR_RATE

# Function to convert to Pounds
def cedis_to_pounds(cedis):
    return cedis * POUND_RATE

# Main program
#Try except error
def main():
    try:
        cedis = float(input("Enter amount in Ghana Cedis (GHS): "))

        usd = cedis_to_usd(cedis)
        pound = cedis_to_pounds(cedis)

        print(f"\n{cedis} GHS is equivalent to:")
        print(f"{usd:.2f} USD")
        print(f"{pound:.2f} GBP")

    except ValueError:
        print("Please enter a valid number.")

# Run the program
main()

