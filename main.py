from method.withdraw import Withdraw
from method.transfer import Transfer
from method.deposit import Deposit

# Users database
users = [
    {"Name": "Rawan", "Password": "1234", "USD": 2700, "IQD": 4000000, "History": []},
    {"Name": "Maryam", "Password": "1236", "USD": 3000, "IQD": 2500000, "History": []},
    {"Name": "Sara", "Password": "12345", "USD": 2000, "IQD": 3500000, "History": []}
]


class Bank:
    def __init__(self, user):
        self.user = user

    def operate(self, operation, currency):
        if operation == "withdraw":
            amount = int(input(f"How much do you want to withdraw ({currency})? "))
            result = Withdraw.execute(self.user, amount, currency)
            print(result)
            self.user["History"].append(
                f"Withdrew {amount} {currency}. Remaining balance: {self.user[currency]} {currency}"
            )

        elif operation == "deposit":
            amount = int(input(f"How much do you want to deposit ({currency})? "))
            result = Deposit.execute(self.user, amount, currency)
            print(result)
            self.user["History"].append(
                f"Deposited {amount} {currency}. New balance: {self.user[currency]} {currency}"
            )

        elif operation == "transfer":
            recipient_name = input("To whom do you want to transfer? ").title()
            recipient = None
            for u in users:
                if u["Name"] == recipient_name:
                    recipient = u
                    break

            if recipient is None:
                print("Recipient does not exist.")
                return
            if recipient["Name"] == self.user["Name"]:
                print("You cannot transfer money to yourself.")
                return

            amount = int(input(f"How much do you want to transfer ({currency})? "))
            result = Transfer.execute(self.user, amount, recipient, currency)
            print(result)

            #this adds history to sender
            self.user["History"].append(
                f"Transferred {amount} {currency} to {recipient['Name']}. "
                f"Remaining balance: {self.user[currency]} {currency}"
            )

            # this one adds history to recipient
            recipient["History"].append(
                f"Received {amount} {currency} from {self.user['Name']}. "
                f"New balance: {recipient[currency]} {currency}"
            )

        elif operation == "history":
            print("\n--- Operation History ---")
            if not self.user["History"]:
                print("No operations yet.")
            else:
                for record in self.user["History"]:
                    print(record)
            print("-------------------------")

        else:
            print("Operation not available.")


while True:
    user_name = input("What is your first name? ").title()
    current_user = None
    for u in users:
        if u["Name"] == user_name:
            current_user = u
            break

    if not current_user:
        print("Name does not exist.")
        continue

    password = input("What is your password? ")
    if password != current_user["Password"]:
        print("Wrong password.")
        continue

    bank = Bank(current_user)

    while True:
        operation = input(
            "Choose operation: Deposit, Withdraw, Transfer, History, or Exit: "
        ).strip().lower()

        if operation == "exit":
            print("Goodbye!")
            break

        if operation in ["deposit", "withdraw", "transfer"]:
            currency = input("Which currency do you want to use (USD/IQD)? ").upper()
            if currency not in ["USD", "IQD"]:
                print("Invalid currency.")
                continue
            bank.operate(operation, currency)

        elif operation == "history":
            bank.operate(operation, None)

        else:
            print("Invalid operation.")

    again = input("Do you want to login with another user? (yes/no): ").lower()
    if again != "yes":
        print("Exiting program.")
        break
