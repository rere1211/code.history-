class Transfer:
    @staticmethod
    def execute(sender, amount, recipient, currency):
        if amount > sender[currency]:
            return "Insufficient funds"
        if sender["Name"] == recipient["Name"]:
            return "You cannot transfer money to yourself!"
        sender[currency] -= amount
        recipient[currency] += amount
        return (
            f"Transferred {amount} {currency} to {recipient['Name']}. "
            f"Your new balance: {sender[currency]} {currency}"
        )
