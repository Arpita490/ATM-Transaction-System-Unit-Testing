class AuthenticationService:
    def __init__(self, database):
        self.database = database

    def verify_user(self, card_number, pin):
        stored_pin = self.database.get_pin(card_number)
        return stored_pin == pin
