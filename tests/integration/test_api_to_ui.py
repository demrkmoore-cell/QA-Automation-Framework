import httpx
from playwright.sync_api import Page

from config.settings import API_TIMEOUT
from pages.products_page import ProductsPage


def test_api_product_data_matches_ui(page: Page, app_server):
    response = httpx.get(
        f"{app_server}/products",
        timeout=API_TIMEOUT,
    )

    assert response.status_code == 200

    api_products = response.json()

    products_page = ProductsPage(page)
    products_page.navigate(app_server)

    ui_product_names = products_page.get_visible_product_names()

    expected_names = [product["name"] for product in api_products]

    assert ui_product_names == expected_names
