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
