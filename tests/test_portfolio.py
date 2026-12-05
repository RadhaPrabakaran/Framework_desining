import pytest

from pages.portfolio import portfolio

@pytest.mark.smoke
def test_social_media(page):
    obj = portfolio(page)
    obj.page_click()