from decimal import Decimal
from html import escape

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel


app = FastAPI(title="Inventory Management App")


class Product(BaseModel):
    id: int
    name: str
    category: str
    price: Decimal
    stock: int


PRODUCTS = [
    Product(id=1, name="Mechanical Keyboard", category="Peripherals", price=Decimal("79.99"), stock=15),
    Product(id=2, name="Wireless Mouse", category="Peripherals", price=Decimal("39.99"), stock=25),
    Product(id=3, name="USB-C Hub", category="Accessories", price=Decimal("49.99"), stock=10),
]


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Inventory Management</title>
    </head>
    <body>
        <h1>Inventory Management</h1>
        <p>QA Automation Framework Test Application</p>

        <nav>
            <a href="/products-page">View Products</a>
            <a href="/health">Health Check</a>
        </nav>
    </body>
    </html>
    """


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/products", response_model=list[Product])
def get_products():
    return PRODUCTS


@app.get("/products-page", response_class=HTMLResponse)
def products_page():
    rows = ""

    for product in PRODUCTS:
        rows += f"""
        <tr>
            <td>{product.id}</td>
            <td>{escape(product.name)}</td>
            <td>{escape(product.category)}</td>
            <td>${product.price:.2f}</td>
            <td>{product.stock}</td>
        </tr>
        """

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Products</title>
    </head>
    <body>
        <h1>Product Inventory</h1>

        <label for="search">Search Products</label>
        <input id="search" name="search" type="text"
               placeholder="Search by product name">

        <table id="product-table">
            <thead>
                <tr>
                    <th>ID</th>
                    <th>Name</th>
                    <th>Category</th>
                    <th>Price</th>
                    <th>Stock</th>
                </tr>
            </thead>
            <tbody>
                {rows}
            </tbody>
        </table>

        <a href="/">Back to Home</a>

        <script>
            const searchInput = document.getElementById("search");
            const rows = document.querySelectorAll("#product-table tbody tr");

            searchInput.addEventListener("input", function () {{
                const searchText = this.value.toLowerCase();

                rows.forEach(function (row) {{
                    const productName = row.cells[1].textContent.toLowerCase();
                    row.style.display = productName.includes(searchText) ? "" : "none";
                }});
            }});
        </script>
    </body>
    </html>
    """


@app.get("/products/{product_id}", response_model=Product)
def get_product(product_id: int):
    for product in PRODUCTS:
        if product.id == product_id:
            return product

    raise HTTPException(status_code=404, detail="Product not found")


@app.get("/search")
def search_products(q: str):
    results = [
        product
        for product in PRODUCTS
        if q.lower() in product.name.lower()
    ]

    return {"results": results}
