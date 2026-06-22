from requests import request

from tests.lava.sdet.api.validation import validate_schema

"""
API часть (Pytest) для https://6a39592564a2d8269223d4e0.mockapi.io/sdet/posts

В очном формате достаточно реализовать ОДИН сценарий из приведённых ниже (на выбор).
Ниже дан рабочий пример (успешное получение списка).

По представленному эндпоинту доступны методы:
    - GET posts/:id
    - POST posts
    - PUT posts/:id
    - DELETE posts/:id

Данные эндпоинты принимают и возвращают json, структуры
    id: number
    createdAt: date.recent
    name: String
    number: Number
    blocks: Array
"""

BASE_URL = "https://6a39592564a2d8269223d4e0.mockapi.io/sdet/posts"


class TestPosts:
    def test_get_posts(self):
        response = request("GET", BASE_URL)

        assert response.status_code == 200
        validate_schema(response.json(), json_path="posts.json")
