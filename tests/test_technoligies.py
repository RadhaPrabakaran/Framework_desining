import pytest

from pages.technoligies import technoligies
@pytest.mark.smoke
def test_Ecommerce(page):
    obj = technoligies(page)
    obj.ecommerce_options_clicking()
@pytest.mark.smoke
def test_mad(page):
    obj = technoligies(page)
    obj.mad_options_clicking()
@pytest.mark.smoke
def test_ai(page):
    obj = technoligies(page)
    obj.ai_options_clicking()