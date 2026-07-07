from pages.blog_contact_page import BlogContact
import pytest


@pytest.mark.smoke
def test_vertical(page):
    blog_page = BlogContact(page)
    blog_page.blog_ops()
    blog_page.contact_us()