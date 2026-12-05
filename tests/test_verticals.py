
import pytest

from pages.verticals import verticals

@pytest.mark.smoke
def test_trading(page):
    obj = verticals(page)
    obj.trading_options_clicking()
@pytest.mark.smoke
def test_RE(page):
    obj = verticals(page)
    obj.re_option_clicking()
@pytest.mark.smoke
def test_hc(page):
    obj = verticals(page)
    obj.hc_option_clicking()
@pytest.mark.smoke
def test_ft(page):
    obj = verticals(page)
    obj.ft_options_clicking()
@pytest.mark.smoke
def test_ca(page):
    obj = verticals(page)
    obj.ca_options_clicking()

