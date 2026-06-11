import pytest
from bt1 import add_balance,transfer

def test_deposit_success():
    assert add_balance(1000) == 1000

def test_transfer_insufficient_balance():
    assert transfer(1000,500) == "InsufficientBalanceError"

def test_invalid_amount():
    assert transfer(-5,150) == "InvalidAmountError"
