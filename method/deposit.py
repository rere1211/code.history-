class Deposit:
    @staticmethod
    def execute(user, amount, currency):
        user[currency] += amount
        return f"Deposited {amount} {currency}. New balance: {user[currency]} {currency}"
