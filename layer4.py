class ATMDatabase:
    def __init__(self):
        self.data = {
            "1111": {"pin": "1234", "balance": 5000},
            "2222": {"pin": "5678", "balance": 3000}
        }

    def get_pin(self, card_number):
        return self.data[card_number]["pin"]

    def get_balance(self, card_number):
        return self.data[card_number]["balance"]

    def update_balance(self, card_number, new_balance):
        self.data[card_number]["balance"] = new_balance
