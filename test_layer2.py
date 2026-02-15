from layer2 import AuthenticationService
from layer4 import ATMDatabase

def test_valid_authentication():
    auth = AuthenticationService(ATMDatabase())
    assert auth.verify_user("1111", "1234") is True

def test_invalid_authentication():
    auth = AuthenticationService(ATMDatabase())
    assert auth.verify_user("1111", "0000") is False
