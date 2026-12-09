from src.category import Category
from src.product import Product


def test_category_init(sample_category, sample_products):
    """Проверка корректности инициализации объекта Category."""
    assert sample_category.name == "Смартфоны"
    assert (
        sample_category.description == "Смартфоны как средство не только коммуникации"
    )
    assert sample_category.products == sample_products
    assert len(sample_category.products) == 2


def test_category_and_product_count(sample_products):
    """Проверка подсчета количества категорий и продуктов."""
    assert Category.category_count == 0
    assert Category.product_count == 0

    cat1 = Category("Смартфоны", "Описание 1", sample_products)
    assert Category.category_count == 1
    assert Category.product_count == 2
    assert cat1.category_count == 1
    assert cat1.product_count == 2

    extra_product = Product("55 QLED 4K", "Фоновая подсветка", 123000.0, 7)
    cat2 = Category("Телевизоры", "Описание 2", [extra_product])
    assert Category.category_count == 2
    assert Category.product_count == 3
    assert cat2.category_count == 2
    assert cat2.product_count == 3
