# ТЗ: Летающая новогодняя елка «Сказка»

Автор: студент 27 (16)
Стихия: воздух  
Проект: Безумные средства передвижения  
Репозиторий: https://github.com/Maxim-Cheg/flying_new_year_tree
Дата заморозки: 2026-12-04  
Версия: 0.1

## 1. Назначение

Летающая новогодняя елка «Сказка» — гибридное средство передвижения, сочетающее магический полёт с праздничным настроением. Предназначена для доставки новогодних подарков и создания праздничной атмосферы над городами. Способна кратковременно приземляться на крыши домов.

![Летающая новогодняя елка «Сказка»](img/flying_new_year_tree.png)

*Рис. 1. Внешний вид летающей новогодней елки «Сказка».*

## 2. Стихия и конструкционный элемент

Стихия: воздух.

Конструкционный элемент: волшебные ветви, создающие подъёмную силу. Размах ветвей задаётся атрибутом `branch_span_m`. При отказе ветвей транспорт не может летать.

Ограничения стихии:
- Основной режим — полёт.
- Может кратковременно приземляться на крыши (`terrain="roof"`), но не предназначена для длительного движения по земле.
- Не предназначена для движения по воде (при попытке — ошибка).

## 3. Публичный интерфейс

### 3.1. Класс

```python
class FlyingNewYearTree:
```

Имя класса: `FlyingNewYearTree`  
Модуль: `flying_new_year_tree.py`

### 3.2. Конструктор

```python
def __init__(
    self,
    name: str,
    height_m: float,
    branch_span_m: float,
    max_speed_kmh: float,
    energy: float = 100.0
):
```

| Параметр | Тип | Единица | Допустимый диапазон | Значение по умолчанию |
|----------|-----|---------|---------------------|----------------------|
| name | str | — | непустая строка | — |
| height_m | float | м | > 0 | — |
| branch_span_m | float | м | > 0 | — |
| max_speed_kmh | float | км/ч | > 0 | — |
| energy | float | условные единицы | 0 ... 100 | 100.0 |

**Допустимые типы числовых параметров:** `int` и `float`. Значение типа `bool` вызывает `TypeError`.

Исключения конструктора:
- `ValueError` — если `name` пустой.
- `ValueError` — если `height_m`, `branch_span_m` или `max_speed_kmh` ≤ 0.
- `ValueError` — если `energy` вне диапазона 0...100.
- `TypeError` — если передан неверный тип (например, `name=123`, `height_m=True`).

### 3.3. Атрибуты

Только публичные:

| Атрибут | Тип | Единица | Доступ | Описание |
|---------|-----|---------|--------|----------|
| name | str | — | чтение | Имя транспорта |
| height_m | float | м | чтение | Высота елки |
| branch_span_m | float | м | чтение | Размах ветвей |
| max_speed_kmh | float | км/ч | чтение | Максимальная скорость |
| energy | float | условные единицы | чтение | Текущий запас энергии |
| position_km | float | км | чтение | Пройденное расстояние |
| is_flying | bool | — | чтение | В воздухе ли транспорт |

### 3.4. Методы

#### 3.4.1. move

```python
def move(self, distance_km: float, terrain: str) -> float:
```

**Назначение:** перемещает транспорт на заданное расстояние в заданной среде.

**Параметры:**
- `distance_km` — расстояние в км, > 0.
- `terrain` — среда: `"air"`, `"roof"`, `"ground"`.

**Возвращает:** время перемещения в часах (float).  
Формула: `время = distance_km / speed`, где `speed` зависит от `terrain`.

**Изменяет:** `position_km`, `energy`, `is_flying`.

**Порядок проверок:**
1. Проверяется `distance_km` (если ≤ 0 → `ValueError`).
2. Проверяется `terrain` (если не из списка → `ValueError`).
3. Проверяется запрет движения по земле (`terrain == "ground"` → `NewYearTreeCannotMove`).
4. Проверяется достаточность энергии.

**Исключения:**
- `ValueError` — если `distance_km` ≤ 0.
- `ValueError` — если `terrain` не из списка.
- `NewYearTreeCannotMove` — если `terrain == "ground"`.
- `NewYearTreeNoStrength` — если энергии недостаточно.
- `TypeError` — если передан неверный тип (например, `distance_km="abc"`, `distance_km=True`).

**Правила:**
- В воздухе скорость = `max_speed_kmh`.
- На крыше скорость = `max_speed_kmh * 0.3`.
- На земле транспорт не может двигаться: `NewYearTreeCannotMove`.
- Энергия тратится: `distance_km * 3` в воздухе, `distance_km * 2` на крыше.
- `is_flying = True`, если `terrain == "air"`, иначе `False`.
- **При любом исключении состояние (`position_km`, `energy`, `is_flying`) не меняется.**
- После успешного `move` с `terrain="air"` `is_flying` остаётся `True`, даже если `energy` стала равна 0. Автоматического приземления при нулевой энергии не происходит.

#### 3.4.2. can_overcome

```python
def can_overcome(self, obstacle: str) -> bool:
```

**Назначение:** проверяет, может ли транспорт преодолеть препятствие.

**Параметры:**
- `obstacle` — тип препятствия: `"wall"`, `"tree"`, `"building"`, `"narrow_passage"`.

**Возвращает:** `True` / `False`.

**Исключения:**
- `ValueError` — если `obstacle` не из списка.
- `NewYearTreeTooWide` — если `obstacle == "narrow_passage"` и `branch_span_m > 3`.

**Правила:**
- `"wall"` — только если `is_flying`.
- `"tree"` — только если `branch_span_m > 3` (иначе `False`).
- `"building"` — только если `height_m > 10` (иначе `False`).
- `"narrow_passage"` — если `branch_span_m > 3`, поднимается `NewYearTreeTooWide`; иначе `True`.

#### 3.4.3. calculate_energy

```python
def calculate_energy(self, distance_km: float, terrain: str) -> float:
```

**Назначение:** рассчитывает затраты энергии без изменения состояния.

**Параметры:**
- `distance_km` — расстояние в км, > 0.
- `terrain` — среда: только `"air"` или `"roof"`. Значение `"ground"` **недопустимо** и вызывает `ValueError`.

**Возвращает:** затраты энергии (float).

**Исключения:**
- `ValueError` — если `distance_km` ≤ 0.
- `ValueError` — если `terrain` не из `["air", "roof"]` (включая `"ground"`).
- `TypeError` — если передан неверный тип.

**Правила:** формула совпадает с `move`, но **состояние не меняется**.

#### 3.4.4. refuel

```python
def refuel(self, amount: float) -> None:
```

**Назначение:** пополняет энергию.

**Параметры:**
- `amount` — количество энергии, > 0.

**Возвращает:** `None`.

**Изменяет:** `energy`, но не выше 100.

**Исключения:**
- `ValueError` — если `amount` ≤ 0.
- `TypeError` — если передан неверный тип.

**Правила:**
- Заправка разрешена в любом состоянии, в том числе в полёте.
- Заправка не меняет `position_km` и `is_flying`.

#### 3.4.5. get_status

```python
def get_status(self) -> dict:
```

**Назначение:** возвращает снимок состояния.

**Возвращает:** **новый** словарь (копию) с ключами:
- `"name"` — str,
- `"energy"` — float,
- `"position_km"` — float,
- `"is_flying"` — bool,
- `"branch_span_m"` — float.

Изменение возвращённого словаря **не влияет** на объект. Два последовательных вызова возвращают разные объекты.

## 4. Сценарии

### 4.1 Модульные тесты

#### Сценарий 1. Обычный полёт
**Дано:** елка с `energy = 100`, `max_speed_kmh = 60`.  
**Когда:** `move(30, "air")`.  
**Тогда:**
- возвращается `0.5` (30 / 60);
- `position_km == 30`;
- `energy == 10` (100 – 30 × 3);
- `is_flying == True`.

#### Сценарий 2. Полёт с нехваткой энергии
**Дано:** `energy = 10`, `max_speed_kmh = 60`.  
**Когда:** `move(30, "air")`.  
**Тогда:** `NewYearTreeNoStrength`, состояние не изменилось.

#### Сценарий 3. Препятствие
**Дано:** елка в полёте (`is_flying = True`).  
**Когда:** `can_overcome("wall")`.  
**Тогда:** `True`.

#### Сценарий 4. Заправка
**Дано:** `energy = 20`.  
**Когда:** `refuel(50)`.  
**Тогда:** `energy == 70`.

### 4.2 Функциональные (сценарные) тесты

#### Сценарий 5. Доставка подарков над заснеженным городом

**Given** елка «Сказка» с высотой 15 м, размахом ветвей 8 м, максимальной скоростью 50 км/ч и энергией 100.  
**And** елка находится на земле.  
**When** пилот командует взлёт на 5 км.  
**Then** елка в воздухе.  
**And** энергия снижается до 85.  
**And** пройдено 5 км.  
**When** пилот летит ещё 10 км.  
**Then** энергия снижается до 55.  
**And** пройдено 15 км.  
**When** пилот пытается преодолеть стену.  
**Then** результат `True`, так как елка в полёте.  
**When** пилот приземляется на крышу и едет 2 км.  
**Then** елка не в воздухе.  
**And** энергия снижается до 51.  
**And** пройдено 17 км.  
**When** пилот пытается ехать по земле 1 км.  
**Then** поднимается `NewYearTreeCannotMove`.  
**When** пилот снова взлетает и летит 3 км.  
**Then** энергия снижается до 42.  
**And** пройдено 20 км.  
**And** елка в воздухе.  
**When** пилот заправляется на 30 единиц.  
**Then** энергия становится 72.  
**And** елка остаётся в воздухе (`is_flying == True`).  
**When** пилот летит ещё 10 км.  
**Then** энергия снижается до 42.  
**And** пройдено 30 км.  
**Then** итоговое состояние: `position_km == 30`, `energy == 42`, `is_flying == True`.

#### Сценарий 6. Ночной облёт препятствий

**Given** елка «Полночь» с высотой 12 м, размахом ветвей 4 м, максимальной скоростью 40 км/ч и энергией 60.  
**And** елка находится на земле.  
**When** пилот взлетает на 2 км.  
**Then** елка в воздухе.  
**And** энергия снижается до 54.  
**And** пройдено 2 км.  
**When** пилот пытается преодолеть дерево.  
**Then** результат `True`, так как размах ветвей 4 > 3.  
**When** пилот пытается преодолеть здание.  
**Then** результат `True`, так как высота 12 > 10.  
**When** пилот пытается пройти через узкий проход.  
**Then** поднимается `NewYearTreeTooWide`, так как размах ветвей 4 > 3.  
**When** пилот приземляется на крышу и едет 1 км.  
**Then** елка не в воздухе.  
**And** энергия снижается до 52.  
**And** пройдено 3 км.  
**When** пилот снова взлетает и летит 5 км.  
**Then** елка в воздухе.  
**And** энергия снижается до 37.  
**And** пройдено 8 км.  
**Then** итоговое состояние: `position_km == 8`, `energy == 37`, `is_flying == True`.

#### Сценарий 7. Аварийная посадка на крышу

**Given** елка «Искра» с высотой 8 м, размахом ветвей 2 м, максимальной скоростью 60 км/ч и энергией 10.  
**And** елка находится на земле.  
**When** пилот запрашивает расчёт энергии на 2 км в воздухе.  
**Then** возвращается `6`.  
**And** состояние не изменилось: `energy == 10`, `position_km == 0`.  
**When** пилот летит 2 км в воздухе.  
**Then** энергия снижается до 4.  
**And** пройдено 2 км.  
**And** елка в воздухе.  
**When** пилот пытается лететь ещё 2 км.  
**Then** поднимается `NewYearTreeNoStrength`.  
**And** состояние не изменилось: `energy == 4`, `position_km == 2`, `is_flying == True`.  
**When** пилот приземляется на крышу и едет 1 км.  
**Then** энергия снижается до 2.  
**And** пройдено 3 км.  
**And** елка не в воздухе.  
**When** пилот заправляется на 1000 единиц.  
**Then** энергия становится 100 (не больше).  
**Then** итоговое состояние: `position_km == 3`, `energy == 100`, `is_flying == False`.

## 5. Граничные случаи

- `move(0, "air")` → `ValueError`.
- `move(0, "ground")` → `ValueError` (сначала проверяется дистанция).
- `move(1, "ground")` → `NewYearTreeCannotMove`.
- `refuel(1000)` при `energy = 50` → `energy == 100`, не больше.
- `move(10, "air")` при `energy = 30` → `energy == 0`, `position_km == 10`, `is_flying == True`.
- `can_overcome("tree")` при `branch_span_m == 3` → `False`.
- `can_overcome("narrow_passage")` при `branch_span_m == 3` → `True`.
- `can_overcome("building")` при `height_m == 10` → `False`.
- `calculate_energy(0, "air")` → `ValueError`.
- `calculate_energy(-1, "roof")` → `ValueError`.

## 6. Исключения

### 6.1. Иерархия

```
CrazyVehicleError
    NewYearTreeError
        NewYearTreeCannotMove
        NewYearTreeNoStrength
        NewYearTreeTooWide
```

### 6.2. Таблица

| Ситуация | Исключение | Сообщение |
|----------|------------|-----------|
| Пустое имя | `ValueError` | `"name must not be empty"` |
| Отрицательная высота | `ValueError` | `"height must be positive"` |
| Отрицательный размах ветвей | `ValueError` | `"branch span must be positive"` |
| Отрицательная макс. скорость | `ValueError` | `"max speed must be positive"` |
| Энергия вне диапазона | `ValueError` | `"energy must be between 0 and 100"` |
| Движение по земле | `NewYearTreeCannotMove` | `"New Year tree cannot move on ground"` |
| Нехватка энергии | `NewYearTreeNoStrength` | `"not enough energy: required X, have Y"` |
| Узкий проход | `NewYearTreeTooWide` | `"passage too narrow for branch span"` |
| Передан неверный тип | `TypeError` | `move("abc", "air")` |
| Передан `bool` вместо числа | `TypeError` | `move(True, "air")` |

## 7. Что вне рамок

- Транспорт не размножается.
- Транспорт не взаимодействует с другими транспортами.
- Нет графики и визуализации.
- Нет сохранения состояния между запусками.
- Нет обработки внешних файлов и API.
- Нет реального физического моделирования полёта.

## 8. Трассируемость «требование → тест»

| Требование | Раздел ТЗ | Тест |
|------------|-----------|------|
| Конструктор валидирует имя | 3.2 | `test_init_empty_name_raises` |
| Конструктор валидирует высоту | 3.2 | `test_init_negative_height_raises` |
| Конструктор валидирует размах ветвей | 3.2 | `test_init_negative_branch_span_raises` |
| Конструктор валидирует макс. скорость | 3.2 | `test_init_negative_max_speed_raises` |
| Конструктор валидирует энергию | 3.2 | `test_init_invalid_energy_raises` |
| Конструктор валидирует тип | 3.2 | `test_init_wrong_type_raises` |
| Конструктор запрещает `bool` | 3.2 | `test_init_bool_raises` |
| Полёт расходует энергию | 3.4.1 | `test_move_air_consumes_energy` |
| Движение по крыше медленнее | 3.4.1 | `test_move_roof_speed_reduced` |
| Земля запрещена | 3.4.1 | `test_move_ground_raises` |
| Нехватка энергии | 3.4.1 | `test_move_insufficient_energy_raises` |
| Неположительное расстояние | 3.4.1 | `test_move_invalid_distance_raises` |
| Неизвестная среда | 3.4.1 | `test_move_invalid_terrain_raises` |
| Порядок проверок: дистанция раньше земли | 3.4.1 | `test_move_zero_distance_ground_raises_value_error` |
| Состояние не меняется при ошибке энергии | 3.4.1 | `test_move_insufficient_energy_state_unchanged` |
| Состояние не меняется при движении по земле | 3.4.1 | `test_move_ground_state_unchanged` |
| Ровное списание до нуля | 3.4.1 / 5 | `test_move_exact_zero_energy` |
| Формула времени | 3.4.1 | `test_move_time_formula` |
| `bool` запрещён в `move` | 3.4.1 | `test_move_bool_raises` |
| Стена в полёте | 3.4.2 | `test_can_overcome_wall_flying` |
| Дерево при размахе > 3 | 3.4.2 | `test_can_overcome_tree_wide_branches` |
| Дерево при размахе ровно 3 | 3.4.2 / 5 | `test_can_overcome_tree_exact_boundary` |
| Здание при высоте > 10 | 3.4.2 | `test_can_overcome_building_tall` |
| Здание при высоте ровно 10 | 3.4.2 / 5 | `test_can_overcome_building_exact_boundary` |
| Узкий проход при размахе > 3 | 3.4.2 | `test_can_overcome_narrow_passage_raises` |
| Узкий проход при размахе ровно 3 | 3.4.2 / 5 | `test_can_overcome_narrow_passage_exact_boundary` |
| Узкий проход при размахе ≤ 3 | 3.4.2 | `test_can_overcome_narrow_passage_ok` |
| Неизвестное препятствие | 3.4.2 | `test_can_overcome_invalid_obstacle_raises` |
| Расчёт энергии для воздуха | 3.4.3 | `test_calculate_energy_air` |
| Расчёт энергии для крыши | 3.4.3 | `test_calculate_energy_roof` |
| Расчёт энергии для земли — ошибка | 3.4.3 | `test_calculate_energy_ground_raises` |
| Расчёт энергии при нулевой дистанции | 3.4.3 | `test_calculate_energy_zero_distance_raises` |
| Расчёт энергии при отрицательной дистанции | 3.4.3 | `test_calculate_energy_negative_distance_raises` |
| Расчёт энергии не меняет состояние | 3.4.3 | `test_calculate_energy_state_unchanged` |
| Заправка увеличивает энергию | 3.4.4 | `test_refuel` |
| Заправка не превышает 100 | 3.4.4 / 5 | `test_refuel_caps_at_100` |
| Заправка 1000 при 50 | 3.4.4 / 5 | `test_refuel_large_amount_capped` |
| Заправка в полёте разрешена | 3.4.4 | `test_refuel_in_flight_allowed` |
| Неположительная заправка | 3.4.4 | `test_refuel_invalid_amount_raises` |
| Статус содержит все ключи | 3.4.5 | `test_get_status_keys` |
| Статус возвращает копию | 3.4.5 | `test_get_status_returns_copy` |
| Иерархия исключений | 6.1 | `test_exception_hierarchy` |
| Сценарий 5 | 4.2 | `test_scenario_delivery_over_snowy_city` |
| Сценарий 6 | 4.2 | `test_scenario_night_obstacle_flight` |
| Сценарий 7 | 4.2 | `test_scenario_emergency_roof_landing` |

## 9. Открытые вопросы

- Что делать, если `move` вызывается дважды подряд?
- Должен ли транспорт автоматически приземляться после `move`?
- Считается ли крыша отдельным режимом или подрежимом полёта?