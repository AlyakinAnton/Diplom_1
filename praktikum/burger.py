from typing import List

from praktikum.bun import Bun
from praktikum.ingredient import Ingredient


class Burger:
    """
    Модель бургера.
    Бургер состоит из булочек и ингредиентов (начинка или соус).
    Ингредиенты можно перемещать и удалять.
    Можно распечать чек с информацией о бургере.
    """

    def __init__(self):
        self.bun = None
        self.ingredients: List[Ingredient] = []

    def set_buns(self, bun: Bun):
        self.bun = bun

    def add_ingredient(self, ingredient: Ingredient):
        self.ingredients.append(ingredient)

    def remove_ingredient(self, index: int):
        del self.ingredients[index]

    def move_ingredient(self, index: int, new_index: int):
        self.ingredients.insert(new_index, self.ingredients.pop(index))

    def get_price(self) -> float:
        price = self.bun.get_price() * 2

        for ingredient in self.ingredients:
            price += ingredient.get_price()

        return price

    def get_receipt(self) -> str:
        receipt_lines = [
            f'(==== {self.bun.get_name()} ====)'
        ]

        for ingredient in self.ingredients:
            receipt_lines.append(
                f'= {ingredient.get_type().lower()} {ingredient.get_name()} ='
            )

        receipt_lines.extend([
            f'(==== {self.bun.get_name()} ====)',
            '',  # Пространство перед ценой
            f'Price: {self.get_price()}'
        ])

        return '\n'.join(receipt_lines)