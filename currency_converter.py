#****************** Task5- Currency Converter **********************


import requests

# Function to fetch exchange rates
def get_exchange_rates(base_currency="USD"):
    """
    Fetch real-time exchange rates using open.er-api.com API.
    Base currency can be changed (default = USD).
    """
    try:
        url = f"https://open.er-api.com/v6/latest/{base_currency}"
        response = requests.get(url)
        data = response.json()

        # Check API result
        if data["result"] == "success":
            return data["rates"]
        else:
            print("❌ Error: Could not fetch exchange rates from API.")
            return None
    except Exception as e:
        print("❌ API call failed:", e)
        return None


# Function to convert currency
def convert_currency(amount, from_currency, to_currency):
    """
    Convert amount from one currency to another using real-time rates.
    """
    rates = get_exchange_rates(from_currency)  # Fetch rates based on source currency
    if rates is None:
        return None

    try:
        converted_amount = amount * rates[to_currency]
        return converted_amount
    except KeyError:
        print("❌ Invalid currency code entered.")
        return None


# Main Program
def main():
    print("*************** Welcome to Real-Time Currency Converter *************** ")

    try:
        # Take user inputs
        amount = float(input("Enter the amount: "))
        from_currency = input("Enter FROM currency code (e.g. USD, INR, EUR): ").upper()
        to_currency = input("Enter TO currency code (e.g. USD, INR, EUR): ").upper()

        # Perform conversion
        result = convert_currency(amount, from_currency, to_currency)

        # Show result
        if result is not None:
            print(f"\n✅ {amount} {from_currency} = {result:.2f} {to_currency}")
    except ValueError:
        print("❌ Invalid amount entered!")


# Run program
if __name__ == "__main__":
    main()