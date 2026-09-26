from playwright.sync_api import Page

from pages.products_page import ProductsPage


def test_products_page_displays_inventory(page: Page, app_server):
    products_page = ProductsPage(page)

    products_page.navigate(app_server)

    assert products_page.get_title() == "Product Inventory"
    assert products_page.get_product_count() == 3

    assert products_page.get_visible_product_names() == [
        "Mechanical Keyboard",
        "Wireless Mouse",
        "USB-C Hub",
    ]


def test_product_search_filters_inventory(page: Page, app_server):
    products_page = ProductsPage(page)

    products_page.navigate(app_server)
    products_page.search("keyboard")

    assert products_page.get_visible_product_names() == [
        "Mechanical Keyboard",
    ]
