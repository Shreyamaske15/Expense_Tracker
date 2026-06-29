# print("----- Expense Tracker Analysis -----")

# import csv
# import pandas as pd
# import matplotlib.pyplot as plt
# from datetime import datetime

# def create_file():
#     try:
#         with open("expenses.csv", "x", newline="") as file:
#             writer = csv.writer(file)
#             writer.writerow(["Date", "Category", "Amount", "Description"])
#     except FileExistsError:
#         pass

# def add_expense():
#     category = input("Enter Category: ")
#     amount = float(input("Enter Amount: "))
#     description = input("Enter Description: ")
#     date = datetime.now().strftime("%Y-%m-%d")

#     with open("expenses.csv", "a", newline="") as file:
#         writer = csv.writer(file)
#         writer.writerow([date, category, amount, description])
#     print("Expense Added Successfully!")

# def view_expenses():
#     try:
#         with open("expenses.csv", "r") as file:
#             print("\n----- ALL EXPENSES -----")
#             print(file.read())
#     except FileNotFoundError:
#         print("No expenses found.")

# def day_wise_analysis():
#     date = input("Enter Date (YYYY-MM-DD): ")
#     df = pd.read_csv("expenses.csv")
#     day_data = df[df["Date"] == date]

#     if day_data.empty:
#         print("No expenses found for this date.")
#         return

#     total = day_data["Amount"].sum()
#     print(f"\nTotal Expense: ₹{total}")
#     print("\nCategory-wise Spending:")
#     category_total = day_data.groupby("Category")["Amount"].sum()
#     print(category_total)

# def generate_pie_chart():
#     date = input("Enter Date (YYYY-MM-DD): ")
#     df = pd.read_csv("expenses.csv")
#     day_data = df[df["Date"] == date]

#     if day_data.empty:
#         print("No expenses found for this date.")
#         return
#     category_total = day_data.groupby("Category")["Amount"].sum()
#     plt.figure(figsize=(6,6))
#     plt.pie(
#         category_total,
#         labels=category_total.index,
#         autopct="%1.1f%%")

#     plt.title(f"Expenses on {date}")
#     plt.savefig("pie_chart.png")
#     plt.show()
#     print("Pie chart generated successfully!")

# def spending_insights():
#     df = pd.read_csv("expenses.csv")
#     daily_total = df.groupby("Date")["Amount"].sum()

#     highest_day = daily_total.idxmax()
#     highest_amount = daily_total.max()

#     lowest_day = daily_total.idxmin()
#     lowest_amount = daily_total.min()

#     print("\n----- SPENDING INSIGHTS -----")
#     print(f"\nHighest Spending Day: {highest_day}")
#     print(f"Amount: ₹{highest_amount}")
#     print(f"\nLowest Spending Day: {lowest_day}")
#     print(f"Amount: ₹{lowest_amount}")


# def menu():

#     while True:
#         print("\n===== EXPENSE TRACKER =====")
#         print("1. Add Expense")
#         print("2. View Expenses")
#         print("3. Day-wise Analysis")
#         print("4. Generate Pie Chart")
#         print("5. Spending Insights")
#         print("6. Exit")

#         choice = input("Enter Choice: ")

#         if choice == "1":
#             add_expense()
#         elif choice == "2":
#             view_expenses()
#         elif choice == "3":
#             day_wise_analysis()
#         elif choice == "4":
#             generate_pie_chart()
#         elif choice == "5":
#             spending_insights()
#         elif choice == "6":
#             print("Exiting...")
#             break
#         else:
#             print("Invalid Choice")

# create_file()
# menu()

#################################

import tkinter as tk
from tkinter import messagebox
import csv
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime


# Create CSV file if not exists
def create_file():
    try:
        with open("expenses.csv", "x", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Date", "Category", "Amount", "Description"])
    except FileExistsError:
        pass


# ADD EXPENSE WINDOW
def open_add_expense():

    add_window = tk.Toplevel(root)
    add_window.title("Add Expense")
    add_window.geometry("300x250")

    tk.Label(add_window, text="Category").pack(pady=5)
    category_entry = tk.Entry(add_window)
    category_entry.pack()

    tk.Label(add_window, text="Amount").pack(pady=5)
    amount_entry = tk.Entry(add_window)
    amount_entry.pack()

    tk.Label(add_window, text="Description").pack(pady=5)
    description_entry = tk.Entry(add_window)
    description_entry.pack()

    def save_expense():

        category = category_entry.get()
        amount = float(amount_entry.get())
        description = description_entry.get()

        date = datetime.now().strftime("%Y-%m-%d")

        with open("expenses.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([date, category, amount, description])

        messagebox.showinfo(
            "Success",
            "Expense Added Successfully!"
        )

        add_window.destroy()

    tk.Button(
        add_window,
        text="Save Expense",
        command=save_expense
    ).pack(pady=15)


# VIEW EXPENSES
def view_expenses():

    try:
        with open("expenses.csv", "r") as file:

            data = file.read()

            messagebox.showinfo(
                "All Expenses",
                data
            )

    except FileNotFoundError:

        messagebox.showerror(
            "Error",
            "No expenses found."
        )


# DAY ANALYSIS WINDOW
def open_day_analysis():

    window = tk.Toplevel(root)
    window.title("Day Analysis")
    window.geometry("300x150")

    tk.Label(window, text="Enter Date (YYYY-MM-DD)").pack(pady=5)

    date_entry = tk.Entry(window)
    date_entry.pack()

    def analyze():

        date = date_entry.get()

        df = pd.read_csv("expenses.csv")

        day_data = df[df["Date"] == date]

        if day_data.empty:
            messagebox.showerror(
                "Error",
                "No expenses found for this date."
            )
            return

        total = day_data["Amount"].sum()

        category_total = day_data.groupby("Category")["Amount"].sum()

        result = f"Total Expense: ₹{total}\n\n"

        for category, amount in category_total.items():
            result += f"{category}: ₹{amount}\n"

        messagebox.showinfo(
            "Day Analysis",
            result
        )

        window.destroy()

    tk.Button(
        window,
        text="Analyze",
        command=analyze
    ).pack(pady=10)


# PIE CHART WINDOW
def open_pie_chart():

    window = tk.Toplevel(root)
    window.title("Pie Chart")
    window.geometry("300x150")

    tk.Label(window, text="Enter Date (YYYY-MM-DD)").pack(pady=5)

    date_entry = tk.Entry(window)
    date_entry.pack()

    def generate():

        date = date_entry.get()

        df = pd.read_csv("expenses.csv")

        day_data = df[df["Date"] == date]

        if day_data.empty:
            messagebox.showerror(
                "Error",
                "No expenses found for this date."
            )
            return

        category_total = day_data.groupby("Category")["Amount"].sum()

        plt.figure(figsize=(6, 6))

        plt.pie(
            category_total,
            labels=category_total.index,
            autopct="%1.1f%%"
        )

        plt.title(f"Expenses on {date}")

        plt.savefig("pie_chart.png")

        plt.show()

        plt.close()


    tk.Button(
        window,
        text="Generate Chart",
        command=generate
    ).pack(pady=10)


# SPENDING INSIGHTS
def spending_insights():

    df = pd.read_csv("expenses.csv")

    daily_total = df.groupby("Date")["Amount"].sum()

    highest_day = daily_total.idxmax()
    highest_amount = daily_total.max()

    lowest_day = daily_total.idxmin()
    lowest_amount = daily_total.min()

    messagebox.showinfo(
        "Spending Insights",
        f"Highest Spending Day: {highest_day}\n"
        f"Amount: ₹{highest_amount}\n\n"
        f"Lowest Spending Day: {lowest_day}\n"
        f"Amount: ₹{lowest_amount}"
    )


# MAIN WINDOW
create_file()

root = tk.Tk()

root.title("Personal Expense Analytics Dashboard")

root.geometry("400x350")

root.configure(bg="lightblue")

tk.Label(
    root,
    text="Personal Expense Analytics Dashboard",
    font=("Arial", 50, "bold")
).pack(pady=40)

tk.Button(
    root,
    text="Add Expense",
    width=25,
    command=open_add_expense
).pack(pady=20)

tk.Button(
    root,
    text="View Expenses",
    width=25,
    command=view_expenses
).pack(pady=20)

tk.Button(
    root,
    text="Day Analysis",
    width=25,
    command=open_day_analysis
).pack(pady=20)

tk.Button(
    root,
    text="Pie Chart",
    width=25,
    command=open_pie_chart
).pack(pady=20)

tk.Button(
    root,
    text="Spending Insights",
    width=25,
    command=spending_insights
).pack(pady=20)

tk.Button(
    root,
    text="Exit",
    width=25,
    command=root.destroy
).pack(pady=60)

tk.Label(
    root,
    text="Developed by Shreya Maske",
    bg="lightblue",
    font=("Arial", 20)
).pack(pady=20)

tk.Label(
    root,
    text="Track • Analyze • Visualize \n Your Expenses",
    bg="lightblue",
    font=("Arial", 20, "italic")
).pack(pady=20)

root.mainloop()
