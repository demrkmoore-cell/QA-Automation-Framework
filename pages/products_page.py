from playwright.sync_api import Page


class ProductsPage:
    def __init__(self, page: Page):
        self.page = page
        self.page_title = page.locator("h1")
        self.search_input = page.locator("#search")
        self.product_table = page.locator("#product-table")
        self.product_rows = page.locator("#product-table tbody tr")

    def navigate(self, base_url: str):
        self.page.goto(f"{base_url}/products-page")

    def get_title(self) -> str:
        return self.page_title.inner_text()

    def get_product_count(self) -> int:
        return self.product_rows.count()

    def get_visible_product_names(self) -> list[str]:
        names = []

        for row in self.product_rows.all():
            if row.is_visible():
                names.append(row.locator("td").nth(1).inner_text())

        return names

    def search(self, text: str):
        self.search_input.fill(text)
