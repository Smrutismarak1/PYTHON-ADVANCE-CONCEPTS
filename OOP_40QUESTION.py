#Q1. Employee Performance Tracker DAY1-14-11-21026
# Intermediate
# Build an Employee class that manages employee performance.

# Requirements:
# 1. Store name, employee_id, and a list of monthly performance scores.
# 2. Calculate the average performance score.
# 3. Find the highest and lowest performance scores.
# 4. Return the employee's performance category:
#    - 90+: Excellent
#    - 75–89: Good
#    - 50–74: Average
#    - Below 50: Poor
# 5. Create three employee objects and display their reports.
# Additional challenge: Identify the employee with the highest average score.


from dataclasses import dataclass


@dataclass
class Employee:

    name: str
    employee_id: str
    performance_scores: list

    # Validate input
    def __post_init__(self):

        if not self.name.strip():
            raise ValueError("Employee name cannot be empty")

        if not self.performance_scores:
            raise ValueError("Performance scores cannot be empty")

        if any(
            isinstance(score, bool) or not isinstance(score, (int, float))
            or not 0 <= score <= 100
            for score in self.performance_scores
        ):
            raise ValueError("Scores must be numbers between 0 and 100")

    # Calculate average
    @property
    def avg_performance(self):
        return sum(self.performance_scores) / len(self.performance_scores)

    # Find highest score
    @property
    def highest_score(self):
        return max(self.performance_scores)

    # Find lowest score
    @property
    def lowest_score(self):
        return min(self.performance_scores)

    # Find performance category
    @property
    def performance_category(self):

        if self.avg_performance >= 90:
            return "Excellent"

        elif self.avg_performance >= 75:
            return "Good"

        elif self.avg_performance >= 50:
            return "Average"

        else:
            return "Poor"

    # Display employee report
    def display(self):

        print("\n-------- EMPLOYEE REPORT --------")

        print(f"Employee Name: {self.name}")
        print(f"Employee ID: {self.employee_id}")

        print(f"Monthly Scores: {self.performance_scores}")

        print(f"Average Performance: {self.avg_performance:.2f}")

        print(f"Highest Score: {self.highest_score}")

        print(f"Lowest Score: {self.lowest_score}")

        print(f"Performance Category: {self.performance_category}")


# Create three employee objects

E1 = Employee("Rohan", "EMP101", [85, 90, 78, 92, 88])

E2 = Employee("Priya", "EMP102", [95, 92, 98, 90, 96])

E3 = Employee("Amit", "EMP103", [40, 45, 38, 50, 42])


# Display reports

E1.display()
E2.display()
E3.display()


# Find employee with highest average performance

employees = [E1, E2, E3]

top_employee = max(
    employees,
    key=lambda employee: employee.avg_performance
)

print("\n-------- TOP PERFORMER --------")

print(f"Name: {top_employee.name}")
print(f"Employee ID: {top_employee.employee_id}")
print(f"Average: {top_employee.avg_performance:.2f}")


# 20-11-2016
# Q2. Bank Account Transaction System
# Advanced
# Build a BankAccount class to manage multiple bank accounts.

# Requirements:
# 1. Store account holder, account number and balance.
# 2. Implement deposit() and withdraw() methods.
# 3. Prevent withdrawals exceeding the available balance.
# 4. Maintain a transaction history for each account.
# 5. Implement transfer() to transfer money between two account objects.
# 6. Display the transaction history of each account.
# Additional challenge:

# If a transfer fails, neither account's balance should change.
from dataclasses import dataclass

class BankAccount:

    # ==========================================
    # CONSTRUCTOR
    # ==========================================

    def __init__(self, account_holder, account_number, balance):

        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance

        # Each account has its own transaction history
        self.transaction_history = []


    # ==========================================
    # DEPOSIT
    # ==========================================

    def deposit(self, amount):

        try:

            if amount <= 0:
                raise ValueError("Amount must be greater than zero")

            self.balance += amount

            self.transaction_history.append({
                "type": "Deposit",
                "amount": amount,
                "balance_after": self.balance
            })

            print(f"Deposit successful: ₹{amount}")

        except ValueError as error:

            print(f"Error: {error}")


    # ==========================================
    # WITHDRAW
    # ==========================================

    def withdraw(self, amount):

        try:

            if amount <= 0:
                raise ValueError("Amount must be greater than zero")

            if amount > self.balance:
                raise ValueError("Insufficient balance")

            self.balance -= amount

            self.transaction_history.append({
                "type": "Withdrawal",
                "amount": amount,
                "balance_after": self.balance
            })

            print(f"Withdrawal successful: ₹{amount}")

        except ValueError as error:

            print(f"Error: {error}")


    # ==========================================
    # MONEY TRANSFER
    # ==========================================

    def transfer(self, other_account, amount):

        try:

            # Validate transfer amount
            if amount <= 0:
                raise ValueError("Transfer amount must be greater than zero")

            # Validate sender's balance
            if amount > self.balance:
                raise ValueError("Insufficient balance for transfer")

            # Prevent transferring to the same account
            if self.account_number == other_account.account_number:
                raise ValueError("Cannot transfer to the same account")

            # ==================================
            # TRANSACTION EXECUTION
            # ==================================

            # Deduct from sender
            self.balance -= amount

            # Add to receiver
            other_account.balance += amount

            # ==================================
            # SENDER TRANSACTION HISTORY
            # ==================================

            self.transaction_history.append({
                "type": "Transfer Sent",
                "amount": amount,
                "to": other_account.account_holder,
                "balance_after": self.balance
            })

            # ==================================
            # RECEIVER TRANSACTION HISTORY
            # ==================================

            other_account.transaction_history.append({
                "type": "Transfer Received",
                "amount": amount,
                "from": self.account_holder,
                "balance_after": other_account.balance
            })

            print(
                f"Transfer successful: ₹{amount} "
                f"from {self.account_holder} "
                f"to {other_account.account_holder}"
            )

        except ValueError as error:

            print(f"Transfer failed: {error}")


    # ==========================================
    # DISPLAY BALANCE
    # ==========================================

    def display_balance(self):

        print("\n------------------------------")
        print(f"Account Holder: {self.account_holder}")
        print(f"Account Number: {self.account_number}")
        print(f"Balance: ₹{self.balance}")
        print("------------------------------")


    # ==========================================
    # DISPLAY TRANSACTION HISTORY
    # ==========================================

    def display_history(self):

        print(f"\nTransaction History: {self.account_holder}")
        print("=" * 50)

        if not self.transaction_history:

            print("No transactions available")

        else:

            for transaction in self.transaction_history:

                print(f"Type: {transaction['type']}")
                print(f"Amount: ₹{transaction['amount']}")

                if "to" in transaction:
                    print(f"Transferred To: {transaction['to']}")

                if "from" in transaction:
                    print(f"Received From: {transaction['from']}")

                print(f"Balance After: ₹{transaction['balance_after']}")

                print("-" * 30)


# ==============================================
# CREATE ACCOUNT OBJECTS
# ==============================================

account1 = BankAccount("Rahul", 101, 5000)

account2 = BankAccount("Priya", 102, 3000)


# ==============================================
# TEST DEPOSIT
# ==============================================

account1.deposit(1000)


# ==============================================
# TEST WITHDRAWAL
# ==============================================

account1.withdraw(500)


# ==============================================
# TEST TRANSFER
# ==============================================

account1.transfer(account2, 1000)


# ==============================================
# DISPLAY BALANCES
# ==============================================

account1.display_balance()

account2.display_balance()


# ==============================================
# DISPLAY TRANSACTION HISTORY
# ==============================================

account1.display_history()

account2.display_history()



# Q3. Inventory Management System
# Build a Product class to manage inventory for an online store.
# Requirements:
# 1. Store product_id, name, price, and quantity.
# 2. Implement a method to add stock.
# 3. Implement a method to sell products.
# 4. Prevent selling more products than available stock.
# 5. Calculate the total inventory value.
# 6. Display products whose stock is below 5 units.
# Additional challenge:
# Create multiple product objects and identify the product contributing the highest value to the total inventory.

class Product:

    def __init__(self, product_id, name, price, quantity):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.quantity = quantity

    # Add stock
    def add_stock(self, amount):

        if amount <= 0:
            print("Invalid quantity!")

        else:
            self.quantity += amount
            print("Stock updated:", self.quantity)

    # Sell stock
    def sell_stock(self, amount):

        if amount <= 0:
            print("Invalid selling quantity!")

        elif amount > self.quantity:
            print("Insufficient stock!")

        else:
            self.quantity -= amount
            total_price = self.price * amount

            print("Product sold successfully!")
            print("Product:", self.name)
            print("Quantity sold:", amount)
            print("Total price: ₹", total_price)
            print("Remaining stock:", self.quantity)


# Create inventory
inventory = {
    101: Product(101, "Laptop", 50000, 10),
    102: Product(102, "Mobile", 20000, 15),
    103: Product(103, "Keyboard", 1500, 20)
}


# Update inventory
def update_inventory(product_id, name, price, quantity):

    if quantity <= 0:
        print("Invalid stock quantity!")

    elif product_id in inventory:
        inventory[product_id].add_stock(quantity)

    else:
        inventory[product_id] = Product(
            product_id, name, price, quantity
        )
        print("New product added!")


# Sell product
def sell_product(product_id, quantity):

    if product_id in inventory:
        inventory[product_id].sell_stock(quantity)

    else:
        print("Product not found in inventory!")


# Test cases

update_inventory(101, "Laptop", 50000, 5)

sell_product(101, 3)

sell_product(102, 20)

sell_product(105, 2)


# Display final inventory
print("\n----- FINAL INVENTORY -----")

for product_id, product in inventory.items():

    print(
        f"ID: {product_id} | "
        f"Name: {product.name} | "
        f"Price: ₹{product.price} | "
        f"Stock: {product.quantity}"
    )


# Q4. Movie Ticket Booking System
# Create a Movie class to manage movie ticket bookings.

# Requirements:
# 1. Store movie name, total seats and ticket price.
# 2. Create a method to book a given number of seats.
# 3. Create a method to cancel booked seats.
# 4. Calculate the total revenue generated.
# 5. Display the remaining available seats.

class Movie:

    def __init__(self, movie_name, total_seats, ticket_price):

        self.movie_name = movie_name
        self.total_seats = total_seats
        self.ticket_price = ticket_price

        self.booked_seats = 0
        self.total_revenue = 0


    # 1. Book tickets
    def book_ticket(self, quantity):

        if quantity <= 0:
            print("Invalid booking quantity!")

        elif quantity <= self.total_seats - self.booked_seats:

            self.booked_seats += quantity

            revenue = self.ticket_price * quantity
            self.total_revenue += revenue

            print(f"\n{quantity} tickets booked successfully!")
            print(f"Movie: {self.movie_name}")
            print(f"Amount: ₹{revenue}")

        else:
            print("Sorry! Not enough seats available.")


    # 2. Cancel tickets
    def cancel_seats(self, quantity):

        if quantity <= 0:
            print("Invalid cancellation quantity!")

        elif quantity <= self.booked_seats:

            self.booked_seats -= quantity

            refund = self.ticket_price * quantity
            self.total_revenue -= refund

            print(f"\n{quantity} tickets cancelled successfully!")
            print(f"Refund amount: ₹{refund}")

        else:
            print("Cannot cancel more seats than booked!")


    # 3. Calculate total revenue
    def calculate_revenue(self):

        print(f"Total revenue: ₹{self.total_revenue}")


    # 4. Display available seats
    def available_seats(self):

        available = self.total_seats - self.booked_seats

        print(f"Movie: {self.movie_name}")
        print(f"Available seats: {available}")


    # 5. Display complete movie details
    def display_details(self):

        print("\n------ MOVIE DETAILS ------")
        print("Movie:", self.movie_name)
        print("Total seats:", self.total_seats)
        print("Booked seats:", self.booked_seats)
        print("Available seats:", self.total_seats - self.booked_seats)
        print("Ticket price: ₹", self.ticket_price)
        print("Total revenue: ₹", self.total_revenue)


# Create movie objects

movies = {
    "Inception": Movie("Inception", 100, 250),
    "Interstellar": Movie("Interstellar", 120, 300),
    "The Dark Knight": Movie("The Dark Knight", 150, 200),
    "Avengers: Endgame": Movie("Avengers: Endgame", 200, 350),
    "3 Idiots": Movie("3 Idiots", 100, 150),
    "Dangal": Movie("Dangal", 80, 180),
    "Jawan": Movie("Jawan", 120, 220),
    "KGF Chapter 2": Movie("KGF Chapter 2", 150, 250),
    "RRR": Movie("RRR", 180, 300),
    "Pushpa 2": Movie("Pushpa 2", 200, 280)
}


# 6. Display available movies

print("------ AVAILABLE MOVIES ------")

for name, movie in movies.items():
    print(f"{name} | Seats: {movie.total_seats} | Price: ₹{movie.ticket_price}")


# 7. Booking and cancellation functions

def book_movie(movie_name, quantity):

    if movie_name in movies:
        movies[movie_name].book_ticket(quantity)

    else:
        print("Movie not found!")


def cancel_movie(movie_name, quantity):

    if movie_name in movies:
        movies[movie_name].cancel_seats(quantity)

    else:
        print("Movie not found!")


# 8. Test the system

book_movie("Inception", 5)

book_movie("Inception", 10)

cancel_movie("Inception", 3)

book_movie("Interstellar", 20)

# Check available seats
movies["Inception"].available_seats()

# Calculate revenue
movies["Inception"].calculate_revenue()

# Display complete details
movies["Inception"].display_details()