class Withdraw:
    @staticmethod
    def execute(user, amount, currency):
        if amount > user[currency]:
            return "Insufficient funds"
        user[currency] -= amount
        return f"Withdrew {amount} {currency}. New balance: {user[currency]} {currency}"
