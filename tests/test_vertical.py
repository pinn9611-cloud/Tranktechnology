import pytest
from pages.vertical_page import Vertical

@pytest.mark.smoke
def test_vertical(page):
    vertical_page = Vertical(page)
    vertical_page.mouse_hover_options()
    vertical_page.trading_option()
    vertical_page.ecommerce_option()
    vertical_page.healthcare_options()
    vertical_page.fintech_ops()
    vertical_page.customer_ops()