import tkinter as tk
from tkinter import messagebox
import yfinance as yf
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt

# Function to fetch stock data
def show_stock():

    symbol = stock_entry.get().upper()

    if symbol == "":
        messagebox.showerror("Error", "Please enter a stock symbol")
        return

    try:
        # Get stock data
        stock = yf.Ticker(symbol)

        info = stock.history(period="5d")

        current_price = info["Close"].iloc[-1]
        previous_price = info["Close"].iloc[-2]

        # Update labels
        company_label.config(text=f"Stock: {symbol}")

        price_label.config(
            text=f"Current Price: ${current_price:.2f}"
        )

        previous_label.config(
            text=f"Previous Close: ${previous_price:.2f}"
        )

        # Clear old graph
        for widget in graph_frame.winfo_children():
            widget.destroy()

        # Create graph
        fig, ax = plt.subplots(figsize=(5, 3))

        ax.plot(info.index, info["Close"], marker="o")

        ax.set_title(f"{symbol} Stock Price")
        ax.set_xlabel("Date")
        ax.set_ylabel("Price")

        # Display graph in Tkinter
        canvas = FigureCanvasTkAgg(fig, master=graph_frame)
        canvas.draw()
        canvas.get_tk_widget().pack()

    except Exception as e:
        messagebox.showerror("Error", f"Could not fetch data\n{e}")


# Main Window
root = tk.Tk()

root.title("Stock Market Dashboard")

root.geometry("700x600")

root.config(bg="#1e1e2f")

# Title
title_label = tk.Label(
    root,
    text="📈 Stock Market Dashboard",
    font=("Arial", 22, "bold"),
    bg="#1e1e2f",
    fg="white"
)

title_label.pack(pady=20)

# Input Frame
input_frame = tk.Frame(root, bg="#1e1e2f")
input_frame.pack(pady=10)

stock_entry = tk.Entry(
    input_frame,
    font=("Arial", 16),
    width=15
)

stock_entry.pack(side=tk.LEFT, padx=10)

search_button = tk.Button(
    input_frame,
    text="Search",
    font=("Arial", 14, "bold"),
    bg="#4CAF50",
    fg="white",
    command=show_stock
)

search_button.pack(side=tk.LEFT)

# Info Labels
company_label = tk.Label(
    root,
    text="Stock: ",
    font=("Arial", 16),
    bg="#1e1e2f",
    fg="white"
)

company_label.pack(pady=10)

price_label = tk.Label(
    root,
    text="Current Price: ",
    font=("Arial", 16),
    bg="#1e1e2f",
    fg="#00ff99"
)

price_label.pack(pady=5)

previous_label = tk.Label(
    root,
    text="Previous Close: ",
    font=("Arial", 16),
    bg="#1e1e2f",
    fg="#ffcc00"
)

previous_label.pack(pady=5)

# Graph Frame
graph_frame = tk.Frame(root, bg="white")
graph_frame.pack(pady=20)

# Run App
root.mainloop()