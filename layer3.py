class TransactionService:
    def __init__(self, database):
        self.database = database

    def withdraw(self, card_number, amount):
        if amount <= 0:
            raise ValueError("Invalid withdrawal amount")

        balance = self.database.get_balance(card_number)

        if amount > balance:
            raise ValueError("Insufficient balance")

        self.database.update_balance(card_number, balance - amount)
        return "Withdrawal successful"

    def deposit(self, card_number, amount):
        if amount <= 0:
            raise ValueError("Invalid deposit amount")

        balance = self.database.get_balance(card_number)
        self.database.update_balance(card_number, balance + amount)
        return "Deposit successful"

    def check_balance(self, card_number):
        return self.database.get_balance(card_number)
