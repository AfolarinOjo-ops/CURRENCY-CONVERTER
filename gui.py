# gui.py
import tkinter as tk
# Imports the tkinter library, Python's standard GUI toolkit.
from tkinter import ttk, messagebox
# Imports themed widgets and pop-up message boxes from tkinter.
from converter import CurrencyConverterService # Import the new class
# Imports the list of available currencies.
from currency import currency_list
# Imports the requests library to make API calls for rates.


class CurrencyApp:
    # Defines the CurrencyApp class to encapsulate all GUI functionalities.
    def __init__(self, master):
        # The constructor initializes the GUI components and variables.
        self.master = master
        # Stores the master (root) window.
        master.title("Currency Converter")
        # Sets the title of the main window.
        master.geometry("450x400") # This geometry will be overridden by fullscreen
        master.resizable(False, False)
        # Disables resizing of the window.
        master.attributes('-fullscreen', True)
        # Makes the application fullscreen.
        master.configure(bg='#E0F2F7') # Light blue background for the window

        # Instantiate the CurrencyConverterService
        self.converter_service = CurrencyConverterService() # Create an instance of the service

        # Define common font and colors for consistency
        self.main_font = ("Helvetica", 18)
        # Larger font for general text.
        self.title_font = ("Helvetica", 24, "bold")
        # Even larger and bold for main titles.
        self.text_color = '#2F4F4F'
        # Dark slate gray for text.
        self.button_color = '#4682B4'
        # Steel blue for buttons.
        self.button_text_color = 'white'
        # White text on buttons.
        self.entry_bg = 'white'
        # White background for entry fields.

        # Variables for storing GUI input and output.
        self.from_currency_var = tk.StringVar()
        # Creates a variable to store the selected "from" currency.
        self.to_currency_var = tk.StringVar()
        # Creates a variable to store the selected "to" currency.
        self.amount_var = tk.StringVar()
        # Creates a variable to store the user-entered amount.
        self.result_var = tk.StringVar()
        # Creates a variable to store and display the conversion result.
        self.exchange_rate_var = tk.StringVar()
        # Creates a variable to display the current exchange rate.

        self._create_widgets()
        # Calls a private method to set up all the GUI widgets.
        self.on_show_rate()
        # Calls on_show_rate initially to display default rate.

    def _create_widgets(self):
        # Defines a private method to create and arrange all the GUI widgets.
        tk.Label(self.master, text="From Currency:", font=self.main_font, fg=self.text_color, bg='#E0F2F7').pack(pady=15)
        # Creates a label for the "From Currency" dropdown with larger font and color.
        self.from_menu = ttk.Combobox(self.master, textvariable=self.from_currency_var, values=currency_list, font=self.main_font)
        # Creates a dropdown menu for selecting the "from" currency with larger font.
        self.from_menu.pack(pady=5)
        # Places the "from" currency dropdown in the window with increased padding.
        self.from_menu.current(0)
        # Sets the default selected item.
        self.from_menu.bind("<<ComboboxSelected>>", lambda event: self.on_show_rate())
        # Binds the selection event to update the exchange rate.

        tk.Label(self.master, text="To Currency:", font=self.main_font, fg=self.text_color, bg='#E0F2F7').pack(pady=15)
        # Creates a label for the "To Currency" dropdown with larger font and color.
        self.to_menu = ttk.Combobox(self.master, textvariable=self.to_currency_var, values=currency_list, font=self.main_font)
        # Creates a dropdown menu for selecting the "to" currency with larger font.
        self.to_menu.pack(pady=5)
        # Places the "to" currency dropdown in the window with increased padding.
        self.to_menu.current(1)
        # Sets the default selected item.
        self.to_menu.bind("<<ComboboxSelected>>", lambda event: self.on_show_rate())
        # Binds the selection event to update the exchange rate.

        tk.Label(self.master, text="Amount:", font=self.main_font, fg=self.text_color, bg='#E0F2F7').pack(pady=15)
        # Creates a label for the "Amount" input field with larger font and color.
        tk.Entry(self.master, textvariable=self.amount_var, font=self.main_font, bg=self.entry_bg, fg=self.text_color, justify='center').pack(pady=5)
        # Creates a text input field for the amount with larger font, colors, and centered text.

        tk.Button(self.master, text="Convert", command=self.on_convert, font=self.main_font, bg=self.button_color, fg=self.button_text_color, activebackground=self.button_color, activeforeground=self.button_text_color, relief='raised', bd=3).pack(pady=30)
        # Creates a "Convert" button with larger font, custom colors, and raised effect.

        # Section for displaying the exchange rate
        tk.Label(self.master, text="Daily Exchange Rate:", font=self.title_font, fg=self.text_color, bg='#E0F2F7').pack(pady=20)
        # Creates a bold label for the exchange rate heading with title font and color.
        self.exchange_rate_label = tk.Label(self.master, textvariable=self.exchange_rate_var, font=self.main_font, fg=self.text_color, bg='#E0F2F7')
        self.exchange_rate_label.pack(pady=10)
        # Creates a label to display the exchange rate with larger font and color.

        tk.Label(self.master, textvariable=self.result_var, font=self.title_font, fg=self.text_color, bg='#E0F2F7').pack(pady=20)
        # Creates a label to display the conversion result with title font and color.

    def on_convert(self):
        # Defines the method that handles the conversion process.
        try:
            # Retrieves the user's selected currencies and amount.
            from_curr = self.from_currency_var.get()
            to_curr = self.to_currency_var.get()
            amount = self.amount_var.get()

            # Calls the conversion method from the service instance.
            result = self.converter_service.convert_currency(from_curr, to_curr, amount)
            # Updates the result variable with the formatted output.
            self.result_var.set(f"{float(amount):.2f} {from_curr} = {result:.2f} {to_curr}")

            # Now, call on_show_rate() here to display the rate simultaneously
            self.on_show_rate() # Re-added this line

        except Exception as e:
            # Displays an error message box if an exception occurs.
            messagebox.showerror("Error", str(e))
            self.result_var.set("Error in conversion!")
            self.exchange_rate_var.set("") # Clear rate on error for consistency


    def on_show_rate(self):
        # Defines the method that fetches and displays the current exchange rate.
        from_curr = self.from_currency_var.get()
        to_curr = self.to_currency_var.get()

        try:
            # Calls the get_exchange_rate method from the service instance.
            direct_exchange_rate = self.converter_service.get_exchange_rate(from_curr, to_curr)
            # Updates the exchange rate variable with the formatted rate.
            self.exchange_rate_var.set(f"Today's Rate: 1 {from_curr} = {direct_exchange_rate:.4f} {to_curr}")

        except ValueError as ve:
            # Handles errors if a currency code is invalid.
            self.exchange_rate_var.set(f"Error: {ve}")
        except RuntimeError as re:
            # Handles API or network related errors from the service.
            self.exchange_rate_var.set(f"Error fetching rate: {re}")
        except Exception as e:
            # Handles any other unexpected errors.
            self.exchange_rate_var.set(f"An unexpected error occurred: {e}")

def launch_app():
    # Defines the function to launch the application.
    root = tk.Tk()
    # Creates the main Tkinter window.
    app = CurrencyApp(root)
    # Instantiates the CurrencyApp class, passing the root window.
    root.mainloop()
    # Starts the Tkinter event loop, keeping the GUI window open.