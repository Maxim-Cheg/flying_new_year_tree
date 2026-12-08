# Test Case Specification для «Летающая новогодняя елка»

## Модульные тесты

| ID | Источник | Предусловие | Вход | Ожидание | Приоритет |
|----|----------|-------------|------|----------|-----------|
| TC-01 | SPEC 3.2 | — | `name=""` | `ValueError` | high |
| TC-02 | SPEC 3.2 | — | `height_m=-1` | `ValueError` | high |
| TC-03 | SPEC 3.2 | — | `branch_span_m=-1` | `ValueError` | high |
| TC-04 | SPEC 3.2 | — | `max_speed_kmh=-50` | `ValueError` | high |
| TC-05 | SPEC 3.2 | — | `energy=-10` | `ValueError` | high |
| TC-06 | SPEC 3.2 | — | `energy=110` | `ValueError` | high |
| TC-07 | SPEC 3.2 | — | `name=123` | `TypeError` | medium |
| TC-08 | SPEC 3.2 | — | `height_m="abc"` | `TypeError` | medium |
| TC-09 | SPEC 3.2 | — | `height_m=True` | `TypeError` | medium |
| TC-10 | SPEC 3.4.1 | `energy=100`, `max_speed_kmh=60` | `move(30, "air")` | returns `0.5`, `position_km=30`, `energy=10`, `is_flying=True` | high |
| TC-11 | SPEC 3.4.1 | `energy=100`, `max_speed_kmh=60` | `move(10, "roof")` | returns `10/18 ≈ 0.5556`, `position_km=10`, `energy=80`, `is_flying=False` | high |
| TC-12 | SPEC 3.4.1 | — | `move(1, "ground")` | `NewYearTreeCannotMove` | high |
| TC-13 | SPEC 3.4.1 | `energy=10` | `move(30, "air")` | `NewYearTreeNoStrength` | high |
| TC-14 | SPEC 3.4.1 | — | `move(0, "air")`, `move(-5, "air")` | `ValueError` | high |
| TC-15 | SPEC 3.4.1 | — | `move(10, "space")` | `ValueError`; состояние не изменилось | high |
| TC-16 | SPEC 3.4.1 | — | `move(0, "ground")` | `ValueError` (порядок проверок: сначала дистанция) | high |
| TC-17 | SPEC 3.4.1 | `energy=10` | `move(30, "air")` | после исключения: `energy=10`, `position_km=0`, `is_flying=False` | high |
| TC-18 | SPEC 3.4.1 | `energy=100` | `move(1, "ground")` | после исключения: `energy=100`, `position_km=0`, `is_flying=False` | high |
| TC-19 | SPEC 3.4.1 / 5 | `energy=30`, `max_speed_kmh=60` | `move(10, "air")` | `energy=0`, `position_km=10`, `is_flying=True` | high |
| TC-20 | SPEC 3.4.1 | `energy=100`, `max_speed_kmh=60` | `move(30, "air")` | возвращает `0.5` (проверка формулы времени) | medium |
| TC-21 | SPEC 3.4.1 | — | `move(True, "air")` | `TypeError` | medium |
| TC-22 | SPEC 3.4.2 | `is_flying=True` | `can_overcome("wall")` | `True` | high |
| TC-23 | SPEC 3.4.2 | `branch_span_m=4` | `can_overcome("tree")` | `True` | high |
| TC-24 | SPEC 3.4.2 | `branch_span_m=2` | `can_overcome("tree")` | `False` | high |
| TC-25 | SPEC 3.4.2 / 5 | `branch_span_m=3` | `can_overcome("tree")` | `False` | high |
| TC-26 | SPEC 3.4.2 | `height_m=12` | `can_overcome("building")` | `True` | high |
| TC-27 | SPEC 3.4.2 | `height_m=8` | `can_overcome("building")` | `False` | high |
| TC-28 | SPEC 3.4.2 / 5 | `height_m=10` | `can_overcome("building")` | `False` | high |
| TC-29 | SPEC 3.4.2 | `branch_span_m=4` | `can_overcome("narrow_passage")` | `NewYearTreeTooWide` | high |
| TC-30 | SPEC 3.4.2 / 5 | `branch_span_m=3` | `can_overcome("narrow_passage")` | `True` | high |
| TC-31 | SPEC 3.4.2 | `branch_span_m=2` | `can_overcome("narrow_passage")` | `True` | high |
| TC-32 | SPEC 3.4.2 | — | `can_overcome("mountain")` | `ValueError` | medium |
| TC-33 | SPEC 3.4.3 | — | `calculate_energy(10, "air")` | `30` | high |
| TC-34 | SPEC 3.4.3 | — | `calculate_energy(10, "roof")` | `20` | high |
| TC-35 | SPEC 3.4.3 | — | `calculate_energy(10, "ground")` | `ValueError` | high |
| TC-36 | SPEC 3.4.3 / 5 | — | `calculate_energy(0, "air")` | `ValueError` | high |
| TC-37 | SPEC 3.4.3 / 5 | — | `calculate_energy(-1, "roof")` | `ValueError` | high |
| TC-38 | SPEC 3.4.3 | `energy=100`, `position_km=0` | `calculate_energy(10, "air")` | после вызова: `energy=100`, `position_km=0` | high |
| TC-39 | SPEC 3.4.4 | `energy=20` | `refuel(50)` | `energy=70` | high |
| TC-40 | SPEC 3.4.4 | `energy=50` | `refuel(100)` | `energy=100` | high |
| TC-41 | SPEC 3.4.4 / 5 | `energy=50` | `refuel(1000)` | `energy=100` | high |
| TC-42 | SPEC 3.4.4 | `is_flying=True`, `energy=20` | `refuel(30)` | `energy=50`, `is_flying=True` | high |
| TC-43 | SPEC 3.4.4 | — | `refuel(0)`, `refuel(-10)` | `ValueError` | medium |
| TC-44 | SPEC 3.4.5 | — | `get_status()` | dict с ключами `name`, `energy`, `position_km`, `is_flying`, `branch_span_m` | high |
| TC-45 | SPEC 3.4.5 | — | `status1 = get_status(); status2 = get_status(); status1["energy"] = 999` | `status1 is not status2`; повторный `get_status()` возвращает исходное значение `energy` | medium |
| TC-46 | SPEC 6.1 | — | проверка `issubclass` | `NewYearTreeCannotMove`, `NewYearTreeNoStrength`, `NewYearTreeTooWide` — подклассы `NewYearTreeError`; `NewYearTreeError` — подкласс `CrazyVehicleError` | high |

## Сценарные тесты

| ID | Источник | Вход | Ожидание | Приоритет |
|----|----------|------|----------|-----------|
| TC-47 | SPEC 4.2 | шаги сценария 5 «Доставка подарков над заснеженным городом» | `position_km=30`, `energy=42`, `is_flying=True`; после `refuel(30)` — `is_flying=True` | high |
| TC-48 | SPEC 4.2 | шаги сценария 6 «Ночной облёт препятствий» | `position_km=8`, `energy=37`, `is_flying=True` | high |
| TC-49 | SPEC 4.2 | шаги сценария 7 «Аварийная посадка на крышу» | `position_km=3`, `energy=100`, `is_flying=False` | high |