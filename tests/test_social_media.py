import pytest

from pages.social_media import socialmedia

@pytest.mark.smoke
def test_social_media(page):
    obj = socialmedia(page)
    obj.socialmediapageclick()