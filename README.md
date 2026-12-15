# Летающая новогодняя елка «Сказка»

Безумное средство передвижения воздушной стихии. Летает над городами,
доставляет подарки и кратковременно приземляется на крыши.
Подробное ТЗ — в `SPEC.md`, тест-кейсы — в `TEST_CASES.md`.

## Установка

Зависимостей нет, нужен только Python 3.8+.

## Быстрый старт

```python
from flying_new_year_tree import FlyingNewYearTree

tree = FlyingNewYearTree(
    name="Сказка",
    height_m=15,
    branch_span_m=8,
    max_speed_kmh=50,
    energy=100,
)

tree.move(5, "air")           # полёт на 5 км
tree.can_overcome("wall")     # True, пока летим
tree.refuel(30)               # заправка в воздухе
print(tree.get_status())