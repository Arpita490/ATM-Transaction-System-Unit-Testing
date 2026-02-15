class ATMInterface:
    def __init__(self, auth_service, transaction_service):
        self.auth_service = auth_service
        self.transaction_service = transaction_service

    def process_request(self, card_number, pin, transaction_type, amount=0):
        if not self.auth_service.verify_user(card_number, pin):
            raise ValueError("Authentication failed")

        if transaction_type == "withdraw":
            return self.transaction_service.withdraw(card_number, amount)

        elif transaction_type == "deposit":
            return self.transaction_service.deposit(card_number, amount)

        elif transaction_type == "balance":
            return self.transaction_service.check_balance(card_number)

        else:
            raise ValueError("Invalid transaction type")
