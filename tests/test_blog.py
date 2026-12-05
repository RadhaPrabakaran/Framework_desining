import pytest

from pages.blog import blog
@pytest.mark.smoke
def test_ct(page):
    obj= blog(page)
    obj.ct_option_clicking()

    