import pytest


@pytest.mark.anyio
async def test_health_check(api_client):
    response = await api_client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


@pytest.mark.anyio
async def test_get_all_products(api_client):
    response = await api_client.get("/products")

    assert response.status_code == 200

    products = response.json()

    assert len(products) == 3
    assert products[0]["name"] == "Mechanical Keyboard"


@pytest.mark.anyio
async def test_get_product_by_id(api_client):
    response = await api_client.get("/products/2")

    assert response.status_code == 200

    product = response.json()

    assert product["name"] == "Wireless Mouse"
    assert product["category"] == "Peripherals"
    assert product["stock"] == 25


@pytest.mark.anyio
async def test_product_not_found(api_client):
    response = await api_client.get("/products/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Product not found"


@pytest.mark.anyio
async def test_search_products(api_client):
    response = await api_client.get("/search", params={"q": "keyboard"})

    assert response.status_code == 200

    results = response.json()["results"]

    assert len(results) == 1
    assert results[0]["name"] == "Mechanical Keyboard"


@pytest.mark.anyio
async def test_products_page_escapes_untrusted_product_text(api_client, monkeypatch):
    from app.main import Product, PRODUCTS
    import app.main as app_module

    original_products = app_module.PRODUCTS
    monkeypatch.setattr(
        app_module,
        "PRODUCTS",
        [
            Product(
                id=99,
                name='<script>alert("xss")</script>',
                category='<img src=x onerror=alert(1)>',
                price="12.50",
                stock=1,
            )
        ],
    )

    try:
        response = await api_client.get("/products-page")
    finally:
        monkeypatch.setattr(app_module, "PRODUCTS", original_products)

    assert response.status_code == 200
    assert '<script>alert("xss")</script>' not in response.text
    assert '&lt;script&gt;alert(&quot;xss&quot;)&lt;/script&gt;' in response.text
    assert '&lt;img src=x onerror=alert(1)&gt;' in response.text
