from praktikum.burger import Burger
from conftest import *
import pytest
import allure

class TestBurger:
    @allure.title('Установка булочки в бургер')
    def test_set_buns_success(self, mock_bun):
        """Проверяется установка булочки в объект Burger."""
        burger = Burger()
        burger.set_buns(mock_bun)
        assert burger.bun is mock_bun

    @allure.title('Добавление ингредиентов в бургер')
    @pytest.mark.parametrize('ingredient', [mock_sauce, mock_filling])
    def test_add_ingredient_success(self, ingredient):
        """Проверяется успешное добавление ингредиентов любого типа."""
        burger = Burger()
        burger.add_ingredient(ingredient)
        assert ingredient in burger.ingredients

    @allure.title('Удаление существующего ингредиента из бургера')
    def test_remove_existing_ingredient_success(self, mock_bun, mock_sauce, mock_filling):
        """Проверяется удаление конкретного ингредиента из бургера."""
        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)
        initial_length = len(burger.ingredients)
        burger.remove_ingredient(1)
        assert len(burger.ingredients) == initial_length - 1
        assert mock_filling not in burger.ingredients

    @allure.title('Ошибка при попытке удалить несуществующий ингредиент')
    def test_remove_nonexistent_ingredient_failure(self, mock_bun):
        """Проверяется поведение при удалении ингредиента с неверным индексом."""
        burger = Burger()
        burger.set_buns(mock_bun)
        with pytest.raises(IndexError):
            burger.remove_ingredient(-1)

    @allure.title('Правильность расчёта стоимости бургера')
    def test_calculate_total_price_success(self, mock_bun, mock_sauce, mock_filling):
        """Проверяется правильный расчёт общей стоимости бургера с несколькими ингредиентами."""
        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)
        expected_price = mock_bun.get_price() * 2 + mock_sauce.get_price() + mock_filling.get_price()
        assert burger.get_price() == expected_price

    @allure.title('Генерация правильного рецепта бургера')
    def test_generate_receipt_success(self, mock_bun, mock_sauce, mock_filling):
        """Проверяется правильное формирование рецепта бургера с указанием всех ингредиентов и цены."""
        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)
        expected_receipt = (
            f"(==== {mock_bun.get_name()} ====)\n"
            f"= sauce {mock_sauce.get_name()} =\n"
            f"= filling {mock_filling.get_name()} =\n"
            f"(==== {mock_bun.get_name()} ====)\n\n"
            f"Price: {burger.get_price()}"
        )
        assert burger.get_receipt() == expected_receipt

    @allure.title('Перемещение ингредиента в списке')
    def test_move_ingredient_success(self, mock_bun, mock_sauce, mock_filling):
        """Проверяется правильность переноса ингредиента в списках ингредиентов."""
        burger = Burger()
        burger.set_buns(mock_bun)
        burger.add_ingredient(mock_sauce)
        burger.add_ingredient(mock_filling)
        initial_order = list(burger.ingredients)
        burger.move_ingredient(0, 1)
        final_order = list(burger.ingredients)
        assert final_order != initial_order
        assert final_order.index(mock_sauce) > initial_order.index(mock_sauce)