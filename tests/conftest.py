import pytest

from src.category import Category
from src.product import Product


@pytest.fixture(autouse=True)
def reset_category_counters():
    """Сбрасывает счетчики класса Category перед каждым тестом."""
    Category.category_count = 0
    Category.product_count = 0


@pytest.fixture
def sample_products():
    """Возвращает список тестовых продуктов."""
    product1 = Product("Samsung Galaxy S23", "256GB, Серый цвет", 180000.0, 5)
    product2 = Product("Iphone 15", "512GB, Gray space", 210000.0, 8)
    return [product1, product2]


@pytest.fixture
def sample_category(sample_products):
    """Возвращает тестовую категорию с продуктами."""
    return Category(
        name="Смартфоны",
        description="Смартфоны как средство не только коммуникации",
        products=sample_products,
    )
