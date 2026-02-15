import pytest
from layer3 import TransactionService
from layer4 import ATMDatabase

def test_withdraw_success():
    service = TransactionService(ATMDatabase())
    result = service.withdraw("1111", 1000)
    assert result == "Withdrawal successful"

def test_withdraw_insufficient_balance():
    service = TransactionService(ATMDatabase())
    with pytest.raises(ValueError):
        service.withdraw("1111", 10000)
