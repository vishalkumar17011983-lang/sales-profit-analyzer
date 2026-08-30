import csv
import os


SALES_FILE = "sales.csv"
EXPENSES_FILE = "expenses.csv"


# ==========================================
# CREATE CSV FILES
# ==========================================

def create_files():

    if not os.path.exists(SALES_FILE):
        with open(SALES_FILE, "w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow([
                "Date",
                "Product",
                "Category",
                "Quantity",
                "Cost Price",
                "Selling Price"
            ])

    if not os.path.exists(EXPENSES_FILE):
        with open(EXPENSES_FILE, "w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow([
                "Date",
                "Expense",
                "Amount"
            ])


# ==========================================
# DISPLAY MENU
# ==========================================

def display_menu():

    print("""
╔══════════════════════════════════╗
║       SALES & PROFIT ANALYZER    ║
╠══════════════════════════════════╣
║ 1. Add Sale                      ║
║ 2. View Sales                    ║
║ 3. Search Sales                  ║
║ 4. Update Sale                   ║
║ 5. Delete Sale                   ║
║ 6. Add Expense                   ║
║ 7. View Expenses                 ║
║ 8. Sales Analysis                ║
║ 9. Product Analysis              ║
║ 10. Monthly Analysis             ║
║ 11. Exit                         ║
╚══════════════════════════════════╝
""")


# ==========================================
# ADD SALE
# ==========================================

def add_sale():

    date = input("Enter sale date (YYYY-MM-DD): ")
    product = input("Enter product name: ")
    category = input("Enter product category: ")

    try:

        quantity = int(input("Enter quantity sold: "))
        cost_price = float(input("Enter cost price: "))
        selling_price = float(input("Enter selling price: "))

        if quantity <= 0:
            print("Quantity must be greater than 0.")
            return

        if cost_price < 0 or selling_price < 0:
            print("Price cannot be negative.")
            return

    except ValueError:

        print("Invalid input. Please enter numbers correctly.")
        return


    with open(SALES_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            date,
            product,
            category,
            quantity,
            cost_price,
            selling_price
        ])


    revenue = quantity * selling_price
    cost = quantity * cost_price
    profit = revenue - cost


    print("\nSale added successfully!")
    print(f"Revenue : ₹{revenue:.2f}")
    print(f"Cost    : ₹{cost:.2f}")
    print(f"Profit  : ₹{profit:.2f}")


# ==========================================
# READ SALES FROM CSV
# ==========================================

def read_sales():

    sales = []

    with open(SALES_FILE, "r", newline="") as file:

        reader = csv.DictReader(file)

        for row in reader:

            row["Quantity"] = int(row["Quantity"])
            row["Cost Price"] = float(row["Cost Price"])
            row["Selling Price"] = float(row["Selling Price"])

            sales.append(row)

    return sales


# ==========================================
# VIEW SALES
# ==========================================

def view_sales():

    sales = read_sales()

    if not sales:

        print("\nNo sales recorded.")
        return


    print("\n" + "=" * 80)
    print("                         SALES RECORDS")
    print("=" * 80)


    for i, sale in enumerate(sales, start=1):

        revenue = sale["Quantity"] * sale["Selling Price"]
        cost = sale["Quantity"] * sale["Cost Price"]
        profit = revenue - cost


        print(f"""
Sale No.       : {i}
Date           : {sale["Date"]}
Product        : {sale["Product"]}
Category       : {sale["Category"]}
Quantity       : {sale["Quantity"]}
Cost Price     : ₹{sale["Cost Price"]:.2f}
Selling Price  : ₹{sale["Selling Price"]:.2f}
Revenue        : ₹{revenue:.2f}
Profit         : ₹{profit:.2f}
{"-" * 80}
""")


# ==========================================
# SEARCH SALES
# ==========================================

def search_sales():

    sales = read_sales()

    if not sales:

        print("\nNo sales recorded.")
        return


    search_term = input(
        "Enter product name or category: "
    ).lower()


    found = False


    print("\n" + "=" * 80)
    print("                    SEARCH RESULTS")
    print("=" * 80)


    for i, sale in enumerate(sales, start=1):

        if (
            search_term in sale["Product"].lower()
            or search_term in sale["Category"].lower()
        ):

            found = True

            revenue = sale["Quantity"] * sale["Selling Price"]
            cost = sale["Quantity"] * sale["Cost Price"]
            profit = revenue - cost


            print(f"""
Sale No.       : {i}
Date           : {sale["Date"]}
Product        : {sale["Product"]}
Category       : {sale["Category"]}
Quantity       : {sale["Quantity"]}
Revenue        : ₹{revenue:.2f}
Profit         : ₹{profit:.2f}
{"-" * 80}
""")


    if not found:

        print("No matching sales found.")


# ==========================================
# UPDATE SALE
# ==========================================

def update_sale():

    sales = read_sales()

    if not sales:

        print("\nNo sales recorded.")
        return


    view_sales()


    try:

        sale_index = int(
            input("Enter sale number to update: ")
        ) - 1

    except ValueError:

        print("Invalid input.")
        return


    if sale_index < 0 or sale_index >= len(sales):

        print("Invalid sale number.")
        return


    sale = sales[sale_index]


    print("\nLeave blank to keep the current value.")


    new_date = input(
        f"Date ({sale['Date']}): "
    )

    new_product = input(
        f"Product ({sale['Product']}): "
    )

    new_category = input(
        f"Category ({sale['Category']}): "
    )

    new_quantity = input(
        f"Quantity ({sale['Quantity']}): "
    )

    new_cost = input(
        f"Cost Price ({sale['Cost Price']}): "
    )

    new_selling = input(
        f"Selling Price ({sale['Selling Price']}): "
    )


    if new_date:
        sale["Date"] = new_date

    if new_product:
        sale["Product"] = new_product

    if new_category:
        sale["Category"] = new_category


    if new_quantity:

        try:

            quantity = int(new_quantity)

            if quantity <= 0:
                print("Quantity must be greater than 0.")
                return

            sale["Quantity"] = quantity

        except ValueError:

            print("Invalid quantity.")
            return


    if new_cost:

        try:

            cost = float(new_cost)

            if cost < 0:
                print("Cost cannot be negative.")
                return

            sale["Cost Price"] = cost

        except ValueError:

            print("Invalid cost price.")
            return


    if new_selling:

        try:

            selling = float(new_selling)

            if selling < 0:
                print("Selling price cannot be negative.")
                return

            sale["Selling Price"] = selling

        except ValueError:

            print("Invalid selling price.")
            return


    # Rewrite entire CSV file

    with open(SALES_FILE, "w", newline="") as file:

        fieldnames = [
            "Date",
            "Product",
            "Category",
            "Quantity",
            "Cost Price",
            "Selling Price"
        ]

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()

        writer.writerows(sales)


    print("\nSale updated successfully!")


# ==========================================
# DELETE SALE
# ==========================================

def delete_sale():

    sales = read_sales()

    if not sales:

        print("\nNo sales recorded.")
        return


    view_sales()


    try:

        sale_index = int(
            input("Enter sale number to delete: ")
        ) - 1

    except ValueError:

        print("Invalid input.")
        return


    if sale_index < 0 or sale_index >= len(sales):

        print("Invalid sale number.")
        return


    sale = sales[sale_index]


    choice = input(
        f"Delete sale for '{sale['Product']}'? (yes/no): "
    ).lower()


    if choice != "yes":

        print("Deletion cancelled.")
        return


    sales.pop(sale_index)


    with open(SALES_FILE, "w", newline="") as file:

        fieldnames = [
            "Date",
            "Product",
            "Category",
            "Quantity",
            "Cost Price",
            "Selling Price"
        ]

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()

        writer.writerows(sales)


    print("Sale deleted successfully!")


# ==========================================
# ADD EXPENSE
# ==========================================

def add_expense():

    date = input("Enter expense date (YYYY-MM-DD): ")
    expense = input("Enter expense name: ")


    try:

        amount = float(
            input("Enter expense amount: ")
        )

        if amount < 0:

            print("Amount cannot be negative.")
            return

    except ValueError:

        print("Invalid amount.")
        return


    with open(EXPENSES_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        writer.writerow([
            date,
            expense,
            amount
        ])


    print("Expense added successfully!")


# ==========================================
# READ EXPENSES
# ==========================================

def read_expenses():

    expenses = []

    with open(EXPENSES_FILE, "r", newline="") as file:

        reader = csv.DictReader(file)

        for row in reader:

            row["Amount"] = float(row["Amount"])

            expenses.append(row)

    return expenses


# ==========================================
# VIEW EXPENSES
# ==========================================

def view_expenses():

    expenses = read_expenses()

    if not expenses:

        print("\nNo expenses recorded.")
        return


    print("\n" + "=" * 60)
    print("                    EXPENSE RECORDS")
    print("=" * 60)


    for i, expense in enumerate(expenses, start=1):

        print(
            f"{i}. "
            f"Date: {expense['Date']}, "
            f"Expense: {expense['Expense']}, "
            f"Amount: ₹{expense['Amount']:.2f}"
        )


# ==========================================
# SALES ANALYSIS
# ==========================================

def sales_analysis():

    sales = read_sales()
    expenses = read_expenses()


    if not sales:

        print("\nNo sales data available.")
        return


    total_quantity = 0
    total_revenue = 0
    total_cost = 0


    for sale in sales:

        quantity = sale["Quantity"]

        revenue = (
            quantity *
            sale["Selling Price"]
        )

        cost = (
            quantity *
            sale["Cost Price"]
        )


        total_quantity += quantity
        total_revenue += revenue
        total_cost += cost


    gross_profit = total_revenue - total_cost


    total_expenses = sum(
        expense["Amount"]
        for expense in expenses
    )


    net_profit = gross_profit - total_expenses


    print("\n" + "=" * 45)
    print("              SALES ANALYSIS")
    print("=" * 45)

    print(f"Total Units Sold : {total_quantity}")
    print(f"Total Revenue    : ₹{total_revenue:.2f}")
    print(f"Total Cost       : ₹{total_cost:.2f}")
    print(f"Gross Profit     : ₹{gross_profit:.2f}")
    print(f"Total Expenses   : ₹{total_expenses:.2f}")
    print(f"Net Profit       : ₹{net_profit:.2f}")


    if total_revenue > 0:

        gross_margin = (
            gross_profit /
            total_revenue
        ) * 100

        net_margin = (
            net_profit /
            total_revenue
        ) * 100


        print(
            f"Gross Profit Margin : "
            f"{gross_margin:.2f}%"
        )

        print(
            f"Net Profit Margin   : "
            f"{net_margin:.2f}%"
        )


    print("=" * 45)


# ==========================================
# PRODUCT ANALYSIS
# ==========================================

def product_analysis():

    sales = read_sales()


    if not sales:

        print("\nNo sales data available.")
        return


    product_summary = {}


    for sale in sales:

        product = sale["Product"]

        quantity = sale["Quantity"]

        revenue = (
            quantity *
            sale["Selling Price"]
        )

        cost = (
            quantity *
            sale["Cost Price"]
        )

        profit = revenue - cost


        if product not in product_summary:

            product_summary[product] = {
                "quantity": 0,
                "revenue": 0,
                "cost": 0,
                "profit": 0
            }


        product_summary[product]["quantity"] += quantity
        product_summary[product]["revenue"] += revenue
        product_summary[product]["cost"] += cost
        product_summary[product]["profit"] += profit


    print("\n" + "=" * 45)
    print("             PRODUCT ANALYSIS")
    print("=" * 45)


    for product, data in product_summary.items():

        print(f"\nProduct: {product}")
        print(f"Units Sold : {data['quantity']}")
        print(f"Revenue    : ₹{data['revenue']:.2f}")
        print(f"Cost       : ₹{data['cost']:.2f}")
        print(f"Profit     : ₹{data['profit']:.2f}")


        if data["revenue"] > 0:

            margin = (
                data["profit"] /
                data["revenue"]
            ) * 100

            print(
                f"Profit Margin : {margin:.2f}%"
            )


        print("-" * 45)


# ==========================================
# MONTHLY ANALYSIS
# ==========================================

def monthly_analysis():

    sales = read_sales()


    if not sales:

        print("\nNo sales data available.")
        return


    monthly_summary = {}


    for sale in sales:

        month = sale["Date"][:7]

        quantity = sale["Quantity"]

        revenue = (
            quantity *
            sale["Selling Price"]
        )

        cost = (
            quantity *
            sale["Cost Price"]
        )

        profit = revenue - cost


        if month not in monthly_summary:

            monthly_summary[month] = {
                "quantity": 0,
                "revenue": 0,
                "cost": 0,
                "profit": 0
            }


        monthly_summary[month]["quantity"] += quantity
        monthly_summary[month]["revenue"] += revenue
        monthly_summary[month]["cost"] += cost
        monthly_summary[month]["profit"] += profit


    print("\n" + "=" * 45)
    print("             MONTHLY ANALYSIS")
    print("=" * 45)


    for month, data in sorted(
        monthly_summary.items()
    ):

        print(f"\nMonth: {month}")
        print(f"Units Sold : {data['quantity']}")
        print(f"Revenue    : ₹{data['revenue']:.2f}")
        print(f"Cost       : ₹{data['cost']:.2f}")
        print(f"Profit     : ₹{data['profit']:.2f}")


        if data["revenue"] > 0:

            margin = (
                data["profit"] /
                data["revenue"]
            ) * 100

            print(
                f"Profit Margin : {margin:.2f}%"
            )


        print("-" * 45)


# ==========================================
# MAIN PROGRAM
# ==========================================

create_files()


while True:

    display_menu()

    choice = input(
        "Enter your choice (1-11): "
    )


    if choice == "1":

        add_sale()


    elif choice == "2":

        view_sales()


    elif choice == "3":

        search_sales()


    elif choice == "4":

        update_sale()


    elif choice == "5":

        delete_sale()


    elif choice == "6":

        add_expense()


    elif choice == "7":

        view_expenses()


    elif choice == "8":

        sales_analysis()


    elif choice == "9":

        product_analysis()


    elif choice == "10":

        monthly_analysis()


    elif choice == "11":

        print("\nExiting the program. Goodbye!")
        break


    else:

        print(
            "\nInvalid choice. "
            "Please enter 1-11."
        )