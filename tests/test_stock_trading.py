import pytest

from pages.stock_trading import stock_trading

@pytest.mark.smoke
def test_stock_trading(page):
    obj = stock_trading(page)
    obj.feature_click()