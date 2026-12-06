import json
from unittest.mock import mock_open, patch

from src.category import Category
from src.product import Product
from src.utils import create_objects_from_json, read_json


def test_read_json():
    """Проверка чтения данных из JSON-файла с помощью мока."""
    mock_data = [
        {
            "name": "Смартфоны",
            "description": "Описание смартфонов",
            "products": [
                {
                    "name": "Samsung Galaxy S23",
                    "description": "256GB, Серый цвет",
                    "price": 180000.0,
                    "quantity": 5,
                }
            ],
        }
    ]
    json_str = json.dumps(mock_data)

    with patch("builtins.open", mock_open(read_data=json_str)) as mock_file:
        result = read_json("fake_path.json")

        assert result == mock_data
        mock_file.assert_called_once()


def test_create_objects_from_json():
    """Проверка создания объектов Category и Product из словаря."""
    raw_data = [
        {
            "name": "Смартфоны",
            "description": "Описание смартфонов",
            "products": [
                {
                    "name": "Samsung Galaxy S23",
                    "description": "256GB, Серый цвет",
                    "price": 180000.0,
                    "quantity": 5,
                },
                {
                    "name": "Iphone 15",
                    "description": "512GB, Gray space",
                    "price": 210000.0,
                    "quantity": 8,
                },
            ],
        }
    ]

    categories = create_objects_from_json(raw_data)

    assert len(categories) == 1
    assert isinstance(categories[0], Category)
    assert categories[0].name == "Смартфоны"
    assert categories[0].description == "Описание смартфонов"

    assert len(categories[0].products) == 2
    assert isinstance(categories[0].products[0], Product)
    assert categories[0].products[0].name == "Samsung Galaxy S23"
    assert categories[0].products[0].price == 180000.0
    assert categories[0].products[1].name == "Iphone 15"
    assert categories[0].products[1].quantity == 8

    assert Category.category_count == 1
    assert Category.product_count == 2


def test_create_objects_from_json_empty():
    """Проверка работы функции при передаче пустого списка."""
    categories = create_objects_from_json([])

    assert categories == []
    assert Category.category_count == 0
    assert Category.product_count == 0