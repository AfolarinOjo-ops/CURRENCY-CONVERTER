# CURRENCY-CONVERTER (Python & Tkinter)

A desktop currency converter application built with Python and Tkinter that fetches live exchange rates from `exchangeratesapi.io`.

> **Note:** This project was built primarily as a hands-on exercise to practice REST API integration, JSON parsing, error handling, and GUI development in Python. Because it is a learning project, it has a few rough edges and limitations (detailed below).

## Features

* **Live Exchange Rates:** Fetches up-to-date currency rates relative to EUR and calculates direct cross-rates between supported currencies.
* **Interactive Desktop GUI:** Built using Python's standard `tkinter` and `ttk` libraries with dropdown menus for currency selection.
* **Supported Currencies:** USD, EUR, GBP, NGN, JPY, CAD, AUD, CHF, CNY, and INR.
* **Real-Time Rate Preview:** Automatically updates the displayed daily exchange rate whenever a currency dropdown selection changes.

## Project Structure

```text
├── main.py         # Entry point to launch the application
├── gui.py          # Tkinter GUI layout, styling, and user interaction logic
├── converter.py    # Service class handling API requests and rate calculations
└── currency.py     # List of supported currency codes
```

## Getting Started

### Prerequisites

* Python 3.x
* The `requests` library

### Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/your-username/your-repo-name.git](https://github.com/your-username/your-repo-name.git)
   cd your-repo-name
   ```

2. **Install dependencies:**
   ```bash
   pip install requests
   ```

3. **Configure your API key:**
   Open `converter.py` and replace the `self.ACCESS_KEY` value with your own free API key from [exchangeratesapi.io](https://exchangeratesapi.io/).

4. **Run the application:**
   ```bash
   python main.py
   ```

## Known Quirks & Limitations

As an API integration practice project, there are a few known flaws you should be aware of:

* **API Rate Limits & Free-Tier Restrictions:** Each dropdown change or conversion triggers a fresh network request (`_fetch_latest_rates`), which can quickly exhaust free-tier API quotas or hit rate limits.
* **Fullscreen Window Lock:** The GUI opens in fullscreen mode (`-fullscreen`, `True`) without an on-screen exit button (use `Alt + F4` or `Cmd + Q` to close the window).
* **Hardcoded API Key:** The API access key is currently stored directly in `converter.py` rather than loaded from environment variables or a `.env` file.
* **Editable Dropdowns:** The `ttk.Combobox` widgets allow users to type custom text instead of being strictly read-only, which will trigger a validation error if an unsupported code is entered.
* **Blocking Network Calls:** API requests run on the main GUI thread, which may cause the interface to briefly freeze on slow internet connections.

## Future Improvements

* Cache fetched exchange rates locally for a session so multiple conversions don't require repeated API calls.
* Move the API key to environment variables for better security.
* Add a windowed mode toggle or an explicit close button to the UI.
* Run API requests asynchronously using Python's `threading` module to keep the GUI responsive.
