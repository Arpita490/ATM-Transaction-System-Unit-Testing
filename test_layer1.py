import pytest
from layer1 import ATMInterface
from layer2 import AuthenticationService
from layer3 import TransactionService
from layer4 import ATMDatabase

def setup_atm():
    db = ATMDatabase()
    auth = AuthenticationService(db)
    transaction = TransactionService(db)
    return ATMInterface(auth, transaction)

def test_invalid_transaction_type():
    atm = setup_atm()
    with pytest.raises(ValueError):
        atm.process_request("1111", "1234", "transfer")
     

def test_authentication_failure():
    atm = setup_atm()
    with pytest.raises(ValueError):
        atm.process_request("1111", "0000", "balance")
