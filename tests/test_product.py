from src.product import Product


def test_product_init():
    """Проверка корректности инициализации объекта Product."""
    product = Product("Xiaomi Redmi Note 11", "1024GB, Синий", 31000.0, 14)

    assert product.name == "Xiaomi Redmi Note 11"
    assert product.description == "1024GB, Синий"
    assert product.price == 31000.0
    assert product.quantity == 14
