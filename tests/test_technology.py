from pages.technology_page import Technology
import pytest


@pytest.mark.smoke
def test_vertical(page):
    tech_page = Technology(page)
    tech_page.ecom_dev_options()