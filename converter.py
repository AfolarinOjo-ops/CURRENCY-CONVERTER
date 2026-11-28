# converter.py
import requests
# Imports the requests library for making HTTP requests.

class CurrencyConverterService:
    # Defines a class to handle all currency conversion and rate fetching logic.

    def __init__(self):
        # The constructor initializes the API access key.
        self.ACCESS_KEY = '15fcfabdc7740ac69948a2937ce13546'
        # Your API access key for exchangeratesapi.io.
        self.BASE_URL = "https://api.exchangeratesapi.io/v1/latest"
        # The base URL for the exchange rates API.

    def _fetch_latest_rates(self):
        # A private helper method to fetch the latest exchange rates from the API.
        params = {'access_key': self.ACCESS_KEY}
        # Sets the access key as a parameter for the API request.
        try:
            response = requests.get(self.BASE_URL, params=params)
            # Sends a GET request to the API.
            response.raise_for_status()  # Raises an HTTPError for bad responses (4xx or 5xx)
            data = response.json()
            # Parses the JSON response.

            if not data.get('success') or 'rates' not in data:
                # Checks if the API call was successful and contains rates.
                error_info = data.get('error', {})
                error_message = error_info.get('info', 'Unknown API error or missing rates.')
                error_code = error_info.get('code', 'N/A')
                raise RuntimeError(f"API data retrieval failed: Code {error_code} - {error_message}")
            return data['rates']
            # Returns the dictionary of exchange rates.
        except requests.exceptions.RequestException as req_err:
            # Catches network or HTTP request-related errors.
            raise RuntimeError(f"Network or API connection error: {req_err}. Check your internet connection or API key.") from req_err
        except Exception as e:
            # Catches any other unexpected errors during API fetching.
            raise RuntimeError(f"An unexpected error occurred while fetching rates: {e}") from e

    def get_exchange_rate(self, from_currency, to_currency):
        # Fetches and calculates the direct exchange rate between two currencies.
        rates = self._fetch_latest_rates()
        # Retrieves the latest rates using the private helper method.

        from_currency_upper = from_currency.upper()
        # Converts 'from' currency code to uppercase.
        to_currency_upper = to_currency.upper()
        # Converts 'to' currency code to uppercase.

        try:
            # Determines the exchange rate for the 'from_currency' relative to EUR (API's base).
            rate_from = 1.0 if from_currency_upper == 'EUR' else rates[from_currency_upper]
            # Determines the exchange rate for the 'to_currency' relative to EUR (API's base).
            rate_to = 1.0 if to_currency_upper == 'EUR' else rates[to_currency_upper]

            # Calculates the direct exchange rate of 1 'from_curr' to 'to_curr'.
            direct_exchange_rate = (1.0 / rate_from) * rate_to
            return direct_exchange_rate
            # Returns the calculated direct exchange rate.
        except KeyError as ke:
            # Catches errors if a currency code is not found in the API's rates.
            raise ValueError(f"Invalid currency code provided: {ke}. Please check your input.") from ke

    def convert_currency(self, from_currency, to_currency, amount):
        # Converts an amount from one currency to another using fetched exchange rates.
        try:
            direct_rate = self.get_exchange_rate(from_currency, to_currency)
            # Gets the direct exchange rate using the class method.
            converted_amount = float(amount) * direct_rate
            # Performs the conversion.
            return converted_amount
            # Returns the converted amount.
        except ValueError as ve:
            # Catches errors if 'amount' cannot be converted to a float or if currency is invalid.
            raise ValueError(f"Invalid input for conversion: {ve}. Please ensure amount is numeric.") from ve
        except Exception as e:
            # Catches any other unexpected errors during the conversion.
            raise RuntimeError(f"An unexpected error occurred during conversion: {e}") from e