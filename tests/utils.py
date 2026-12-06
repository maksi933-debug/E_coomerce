import json
import os

from src.product import Product
from src.category import Category


def read_json(path: str) -> list[dict]:
    """Читает JSON-файл и возвращает список словарей."""
    full_path = os.path.abspath(path)
    with open(full_path, "r", encoding="UTF-8") as file:
        data = json.load(file)
    return data


def create_objects_from_json(data: list[dict]) -> list[Category]:
    """Создает объекты Category и Product из списка словарей."""
    categories = []
    for category in data:
        products = []
        raw_products = category.pop("products", [])

        for product in raw_products:
            products.append(Product(**product))

        categories.append(Category(**category, products=products))
    return categories


if __name__ == "__main__":
 
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    json_path = os.path.join(base_dir, "data", "products.json")

    raw_data = read_json(json_path)
    categories_data = create_objects_from_json(raw_data)

    print(categories_data)
    print(f"Всего категорий: {Category.category_count}")
    print(f"Всего товаров: {Category.product_count}")