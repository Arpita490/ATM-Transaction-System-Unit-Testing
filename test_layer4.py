from layer4 import ATMDatabase

def test_get_balance():
    db = ATMDatabase()
    assert db.get_balance("1111") == 5000

def test_update_balance():
    db = ATMDatabase()
    db.update_balance("1111", 4000)
    assert db.get_balance("1111") == 4000
