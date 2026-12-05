
import pytest

from pages.contactus import contactus

@pytest.mark.smoke
def test_contactus(page):
    obj = contactus(page)
    obj.form_filling()
@pytest.mark.smoke
def test_dev_list(page):
    obj = contactus(page)
    obj.dev_list_clicking()
@pytest.mark.smoke
def test_new_window(page):
    obj = contactus(page)
    obj.new_window()

