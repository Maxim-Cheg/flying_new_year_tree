# Ревью ТЗ «Летающая новогодняя ёлка „Сказка“»

**Ревьюер** — Филиппов Даниил Викторович, БСБО-16-23, № 23, роль B.  
**Автор ТЗ** — Чеглаков Максим Витальевич, № 27.  
**Дата** — 08.12.2026. **Версия ТЗ** — 0.1.

Проверены [SPEC.md](https://github.com/Maxim-Cheg/flying_new_year_tree/blob/73c58af59dba9f93570b44a1c7f02e858e87314a/SPEC.md), [TEST_CASES.md](https://github.com/Maxim-Cheg/flying_new_year_tree/blob/73c58af59dba9f93570b44a1c7f02e858e87314a/TEST_CASES.md) и [исходники тестов](https://github.com/Maxim-Cheg/flying_new_year_tree/blob/73c58af59dba9f93570b44a1c7f02e858e87314a/tests/test_flying_new_year_tree.py) на коммите [`73c58af`](https://github.com/Maxim-Cheg/flying_new_year_tree/tree/73c58af59dba9f93570b44a1c7f02e858e87314a).

## Что понятно

Описаны скорость и расход энергии в воздухе и на крыше, условия проходимости препятствий и состояние ёлки после успешного движения. В сценарии аварийной посадки можно проследить, сколько энергии остаётся после неудачной попытки продолжить полёт и после движения по крыше.

## Замечания

### R-1. Неоднозначность — допустимые числовые типы

**Где.** [SPEC, § 3.2](https://github.com/Maxim-Cheg/flying_new_year_tree/blob/73c58af59dba9f93570b44a1c7f02e858e87314a/SPEC.md#32-конструктор), [SPEC, § 3.4.1](https://github.com/Maxim-Cheg/flying_new_year_tree/blob/73c58af59dba9f93570b44a1c7f02e858e87314a/SPEC.md#341-move), [TCS, TC-08 и TC-09](https://github.com/Maxim-Cheg/flying_new_year_tree/blob/73c58af59dba9f93570b44a1c7f02e858e87314a/TEST_CASES.md#модульные-тесты).

**Что неясно.** В сигнатурах числовые параметры обозначены как `float`, а неверный тип должен вызывать `TypeError`. При этом в TC-09 и его автотесте используются целые числа: `max_speed_kmh=60`, `energy=100` и `move(30, "air")`. По тесту целые числа допустимы. Из ТЗ неясно, что делать с `True`. Проверка через `isinstance(value, (int, float))` пропустит его как `1`, а явный запрет `bool` приведёт к `TypeError`. TC-08 проверяет строку `"abc"` в поле `height_m`, поэтому обе трактовки совместимы с этим тестом.

**Предложение.** В одном месте определить допустимые типы для всех числовых параметров. Например, принимать `int` и `float`, а для `bool` выдавать `TypeError`. Закрепить это проверками `height_m=True` и `move(True, "air")`.

### R-2. Непокрытый случай — нулевая и отрицательная дистанция в `calculate_energy`

**Где.** [SPEC, § 3.4.3](https://github.com/Maxim-Cheg/flying_new_year_tree/blob/73c58af59dba9f93570b44a1c7f02e858e87314a/SPEC.md#343-calculate_energy), [TCS, TC-13 и TC-27–TC-30](https://github.com/Maxim-Cheg/flying_new_year_tree/blob/73c58af59dba9f93570b44a1c7f02e858e87314a/TEST_CASES.md#модульные-тесты), [тесты расчёта энергии](https://github.com/Maxim-Cheg/flying_new_year_tree/blob/73c58af59dba9f93570b44a1c7f02e858e87314a/tests/test_flying_new_year_tree.py).

**Что пропущено.** ТЗ требует `ValueError` при `distance_km <= 0`. В TC-27–TC-30 дистанция везде равна 10, а отрицательный кейс TC-29 проверяет запрет среды `"ground"`. Ноль и отрицательное расстояние в TC-13 проверяются только у `move`. Реализация `calculate_energy`, которая умножает любую дистанцию на коэффициент, пройдёт эти проверки, если отдельно обрабатывает недопустимую среду.

**Предложение.** Добавить в таблицу и автотест варианты `calculate_energy(0, "air")` и `calculate_energy(-1, "roof")`. В обоих случаях ожидать `ValueError` и проверить, что снимок состояния не изменился.

### R-3. Противоречие — заправка в полёте одновременно открыта и обязательна

**Где.** [SPEC, § 3.4.4](https://github.com/Maxim-Cheg/flying_new_year_tree/blob/73c58af59dba9f93570b44a1c7f02e858e87314a/SPEC.md#344-refuel), [SPEC, § 4.2, сценарий 5](https://github.com/Maxim-Cheg/flying_new_year_tree/blob/73c58af59dba9f93570b44a1c7f02e858e87314a/SPEC.md#сценарий-5-доставка-подарков-над-заснеженным-городом), [SPEC, § 9](https://github.com/Maxim-Cheg/flying_new_year_tree/blob/73c58af59dba9f93570b44a1c7f02e858e87314a/SPEC.md#9-открытые-вопросы), [TCS, TC-38](https://github.com/Maxim-Cheg/flying_new_year_tree/blob/73c58af59dba9f93570b44a1c7f02e858e87314a/TEST_CASES.md#сценарные-тесты).

**В чём расхождение.** В § 9 оставлен открытым вопрос о вызове `refuel` во время полёта. В сценарии 5 ёлка после `move(3, "air")` находится в воздухе с запасом 42, сразу выполняет `refuel(30)` и получает 72 единицы энергии. Автотест TC-38 воспроизводит эту последовательность. Если разработчик решит разрешить заправку только после посадки, сценарий упадёт. Если же ошибочная реализация сама посадит ёлку при заправке, текущая проверка после `refuel` этого не увидит. Следующий `move(10, "air")` снова выставляет `is_flying=True`.

**Предложение.** Явно разрешить заправку в воздухе в § 3.4.4 и закрыть этот вопрос в § 9. В сценарии 5 и TC-38 сразу после `refuel(30)` проверять `energy == 72`, `position_km == 20` и `is_flying is True`.

По каждому замечанию можно записать решение в `RESPONSES.md` — «принято», «отклонено с обоснованием» или «отложено».
