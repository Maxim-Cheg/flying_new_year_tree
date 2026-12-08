import unittest
from flying_new_year_tree import (
    FlyingNewYearTree,
    NewYearTreeCannotMove,
    NewYearTreeNoStrength,
    NewYearTreeTooWide,
    NewYearTreeError,
    CrazyVehicleError,
)


class TestFlyingNewYearTree(unittest.TestCase):

    # ---------- Конструктор ----------

    def test_init_empty_name_raises(self):
        """TC-01: Пустое имя вызывает ValueError."""
        with self.assertRaisesRegex(ValueError, "name must not be empty"):
            FlyingNewYearTree("", 10, 5, 50)

    def test_init_negative_height_raises(self):
        """TC-02: Отрицательная высота вызывает ValueError."""
        with self.assertRaisesRegex(ValueError, "height must be positive"):
            FlyingNewYearTree("Tree", -1, 5, 50)

    def test_init_negative_branch_span_raises(self):
        """TC-03: Отрицательный размах ветвей вызывает ValueError."""
        with self.assertRaisesRegex(ValueError, "branch span must be positive"):
            FlyingNewYearTree("Tree", 10, -1, 50)

    def test_init_negative_max_speed_raises(self):
        """TC-04: Отрицательная максимальная скорость вызывает ValueError."""
        with self.assertRaisesRegex(ValueError, "max speed must be positive"):
            FlyingNewYearTree("Tree", 10, 5, -50)

    def test_init_invalid_energy_raises(self):
        """TC-05, TC-06: Энергия вне диапазона 0..100 вызывает ValueError."""
        with self.assertRaisesRegex(ValueError, "energy must be between 0 and 100"):
            FlyingNewYearTree("Tree", 10, 5, 50, energy=-10)
        with self.assertRaisesRegex(ValueError, "energy must be between 0 and 100"):
            FlyingNewYearTree("Tree", 10, 5, 50, energy=110)

    def test_init_wrong_type_raises(self):
        """TC-07, TC-08: Неверный тип вызывает TypeError."""
        with self.assertRaises(TypeError):
            FlyingNewYearTree(123, 10, 5, 50)
        with self.assertRaises(TypeError):
            FlyingNewYearTree("Tree", "abc", 5, 50)

    def test_init_bool_raises(self):
        """TC-09: bool вместо числа вызывает TypeError."""
        with self.assertRaises(TypeError):
            FlyingNewYearTree("Tree", True, 5, 50)

    # ---------- move ----------

    def test_move_air_consumes_energy(self):
        """TC-10: Полёт расходует энергию и возвращает время."""
        tree = FlyingNewYearTree("Tree", 10, 5, 60, energy=100)
        time = tree.move(30, "air")
        self.assertAlmostEqual(time, 0.5)
        self.assertEqual(tree.position_km, 30)
        self.assertAlmostEqual(tree.energy, 10)
        self.assertTrue(tree.is_flying)

    def test_move_roof_speed_reduced(self):
        """TC-11: Движение по крыше медленнее и тратит меньше энергии."""
        tree = FlyingNewYearTree("Tree", 10, 5, 60, energy=100)
        time = tree.move(10, "roof")
        expected_time = 10 / (60 * 0.3)  # 10 / 18
        self.assertAlmostEqual(time, expected_time, places=4)
        self.assertEqual(tree.position_km, 10)
        self.assertAlmostEqual(tree.energy, 80)
        self.assertFalse(tree.is_flying)

    def test_move_ground_raises(self):
        """TC-12: Движение по земле вызывает NewYearTreeCannotMove."""
        tree = FlyingNewYearTree("Tree", 10, 5, 60, energy=100)
        with self.assertRaisesRegex(NewYearTreeCannotMove, "cannot move on ground"):
            tree.move(1, "ground")

    def test_move_insufficient_energy_raises(self):
        """TC-13: Нехватка энергии вызывает NewYearTreeNoStrength."""
        tree = FlyingNewYearTree("Tree", 10, 5, 60, energy=10)
        with self.assertRaisesRegex(NewYearTreeNoStrength, "not enough energy"):
            tree.move(30, "air")

    def test_move_invalid_distance_raises(self):
        """TC-14: Неположительное расстояние вызывает ValueError."""
        tree = FlyingNewYearTree("Tree", 10, 5, 60)
        with self.assertRaises(ValueError):
            tree.move(0, "air")
        with self.assertRaises(ValueError):
            tree.move(-5, "air")

    def test_move_invalid_terrain_raises(self):
        """TC-15: Неизвестная среда вызывает ValueError, состояние не меняется."""
        tree = FlyingNewYearTree("Tree", 10, 5, 60, energy=100)
        with self.assertRaises(ValueError):
            tree.move(10, "space")
        self.assertAlmostEqual(tree.energy, 100)
        self.assertEqual(tree.position_km, 0)
        self.assertFalse(tree.is_flying)

    def test_move_zero_distance_ground_raises_value_error(self):
        """TC-16: move(0, "ground") → ValueError (сначала проверяется дистанция)."""
        tree = FlyingNewYearTree("Tree", 10, 5, 60, energy=100)
        with self.assertRaises(ValueError):
            tree.move(0, "ground")
        self.assertAlmostEqual(tree.energy, 100)
        self.assertEqual(tree.position_km, 0)
        self.assertFalse(tree.is_flying)

    def test_move_insufficient_energy_state_unchanged(self):
        """TC-17: При NewYearTreeNoStrength состояние не меняется."""
        tree = FlyingNewYearTree("Tree", 10, 5, 60, energy=10)
        with self.assertRaises(NewYearTreeNoStrength):
            tree.move(30, "air")
        self.assertAlmostEqual(tree.energy, 10)
        self.assertEqual(tree.position_km, 0)
        self.assertFalse(tree.is_flying)

    def test_move_ground_state_unchanged(self):
        """TC-18: При NewYearTreeCannotMove состояние не меняется."""
        tree = FlyingNewYearTree("Tree", 10, 5, 60, energy=100)
        with self.assertRaises(NewYearTreeCannotMove):
            tree.move(1, "ground")
        self.assertAlmostEqual(tree.energy, 100)
        self.assertEqual(tree.position_km, 0)
        self.assertFalse(tree.is_flying)

    def test_move_exact_zero_energy(self):
        """TC-19: Граничный случай — энергия ровно до нуля.
        move(10, "air") при energy=30 → расход 10 * 3 = 30, energy=0.
        is_flying остаётся True.
        """
        tree = FlyingNewYearTree("Tree", 10, 5, 60, energy=30)
        tree.move(10, "air")
        self.assertAlmostEqual(tree.energy, 0)
        self.assertEqual(tree.position_km, 10)
        self.assertTrue(tree.is_flying)

    def test_move_time_formula(self):
        """TC-20: Проверка формулы времени."""
        tree = FlyingNewYearTree("Tree", 10, 5, 60, energy=100)
        time = tree.move(30, "air")
        self.assertAlmostEqual(time, 30 / 60)

    def test_move_bool_raises(self):
        """TC-21: bool вместо числа в move вызывает TypeError."""
        tree = FlyingNewYearTree("Tree", 10, 5, 60)
        with self.assertRaises(TypeError):
            tree.move(True, "air")

    # ---------- can_overcome ----------

    def test_can_overcome_wall_flying(self):
        """TC-22: Стена преодолевается только в полёте."""
        tree = FlyingNewYearTree("Tree", 10, 5, 60)
        self.assertFalse(tree.can_overcome("wall"))
        tree.move(1, "air")
        self.assertTrue(tree.can_overcome("wall"))
        tree.move(1, "roof")
        self.assertFalse(tree.can_overcome("wall"))

    def test_can_overcome_tree_wide_branches(self):
        """TC-23, TC-24: Дерево преодолевается при размахе ветвей > 3."""
        tree_wide = FlyingNewYearTree("Tree", 10, 4, 60)
        self.assertTrue(tree_wide.can_overcome("tree"))
        tree_narrow = FlyingNewYearTree("Tree", 10, 2, 60)
        self.assertFalse(tree_narrow.can_overcome("tree"))

    def test_can_overcome_tree_exact_boundary(self):
        """TC-25: При размахе ровно 3 дерево не преодолевается."""
        tree = FlyingNewYearTree("Tree", 10, 3, 60)
        self.assertFalse(tree.can_overcome("tree"))

    def test_can_overcome_building_tall(self):
        """TC-26, TC-27: Здание преодолевается при высоте > 10."""
        tree_tall = FlyingNewYearTree("Tree", 12, 5, 60)
        self.assertTrue(tree_tall.can_overcome("building"))
        tree_short = FlyingNewYearTree("Tree", 8, 5, 60)
        self.assertFalse(tree_short.can_overcome("building"))

    def test_can_overcome_building_exact_boundary(self):
        """TC-28: При высоте ровно 10 здание не преодолевается."""
        tree = FlyingNewYearTree("Tree", 10, 5, 60)
        self.assertFalse(tree.can_overcome("building"))

    def test_can_overcome_narrow_passage_raises(self):
        """TC-29: Узкий проход вызывает NewYearTreeTooWide при размахе > 3."""
        tree = FlyingNewYearTree("Tree", 10, 4, 60)
        with self.assertRaisesRegex(NewYearTreeTooWide, "passage too narrow"):
            tree.can_overcome("narrow_passage")

    def test_can_overcome_narrow_passage_exact_boundary(self):
        """TC-30: При размахе ровно 3 узкий проход проходим."""
        tree = FlyingNewYearTree("Tree", 10, 3, 60)
        self.assertTrue(tree.can_overcome("narrow_passage"))

    def test_can_overcome_narrow_passage_ok(self):
        """TC-31: Узкий проход проходим при размахе ≤ 3."""
        tree = FlyingNewYearTree("Tree", 10, 2, 60)
        self.assertTrue(tree.can_overcome("narrow_passage"))

    def test_can_overcome_invalid_obstacle_raises(self):
        """TC-32: Неизвестное препятствие вызывает ValueError."""
        tree = FlyingNewYearTree("Tree", 10, 5, 60)
        with self.assertRaises(ValueError):
            tree.can_overcome("mountain")

    # ---------- calculate_energy ----------

    def test_calculate_energy_air(self):
        """TC-33: Расчёт энергии для воздуха."""
        tree = FlyingNewYearTree("Tree", 10, 5, 60)
        cost = tree.calculate_energy(10, "air")
        self.assertAlmostEqual(cost, 30)

    def test_calculate_energy_roof(self):
        """TC-34: Расчёт энергии для крыши."""
        tree = FlyingNewYearTree("Tree", 10, 5, 60)
        cost = tree.calculate_energy(10, "roof")
        self.assertAlmostEqual(cost, 20)

    def test_calculate_energy_ground_raises(self):
        """TC-35: Расчёт энергии для земли вызывает ValueError."""
        tree = FlyingNewYearTree("Tree", 10, 5, 60)
        with self.assertRaises(ValueError):
            tree.calculate_energy(10, "ground")

    def test_calculate_energy_zero_distance_raises(self):
        """TC-36: calculate_energy(0, "air") вызывает ValueError."""
        tree = FlyingNewYearTree("Tree", 10, 5, 60)
        with self.assertRaises(ValueError):
            tree.calculate_energy(0, "air")

    def test_calculate_energy_negative_distance_raises(self):
        """TC-37: calculate_energy(-1, "roof") вызывает ValueError."""
        tree = FlyingNewYearTree("Tree", 10, 5, 60)
        with self.assertRaises(ValueError):
            tree.calculate_energy(-1, "roof")

    def test_calculate_energy_state_unchanged(self):
        """TC-38: calculate_energy не меняет состояние."""
        tree = FlyingNewYearTree("Tree", 10, 5, 60, energy=100)
        tree.calculate_energy(10, "air")
        self.assertAlmostEqual(tree.energy, 100)
        self.assertEqual(tree.position_km, 0)
        self.assertFalse(tree.is_flying)

    # ---------- refuel ----------

    def test_refuel(self):
        """TC-39: Заправка увеличивает энергию."""
        tree = FlyingNewYearTree("Tree", 10, 5, 60, energy=20)
        tree.refuel(50)
        self.assertAlmostEqual(tree.energy, 70)

    def test_refuel_caps_at_100(self):
        """TC-40: Заправка не превышает 100."""
        tree = FlyingNewYearTree("Tree", 10, 5, 60, energy=50)
        tree.refuel(100)
        self.assertAlmostEqual(tree.energy, 100)

    def test_refuel_large_amount_capped(self):
        """TC-41: Граничный случай — refuel(1000) при energy=50."""
        tree = FlyingNewYearTree("Tree", 10, 5, 60, energy=50)
        tree.refuel(1000)
        self.assertAlmostEqual(tree.energy, 100)

    def test_refuel_in_flight_allowed(self):
        """TC-42: Заправка в полёте разрешена и не меняет is_flying."""
        tree = FlyingNewYearTree("Tree", 10, 5, 60, energy=20)
        tree.move(1, "air")  # теперь в полёте, energy = 20 - 3 = 17
        self.assertTrue(tree.is_flying)
        tree.refuel(30)
        self.assertAlmostEqual(tree.energy, 47)
        self.assertTrue(tree.is_flying)
        self.assertEqual(tree.position_km, 1)

    def test_refuel_invalid_amount_raises(self):
        """TC-43: Неположительная заправка вызывает ValueError."""
        tree = FlyingNewYearTree("Tree", 10, 5, 60)
        with self.assertRaises(ValueError):
            tree.refuel(0)
        with self.assertRaises(ValueError):
            tree.refuel(-10)

    # ---------- get_status ----------

    def test_get_status_keys(self):
        """TC-44: get_status возвращает словарь с нужными ключами."""
        tree = FlyingNewYearTree("Tree", 10, 5, 60)
        status = tree.get_status()
        expected_keys = {"name", "energy", "position_km", "is_flying", "branch_span_m"}
        self.assertEqual(set(status.keys()), expected_keys)
        self.assertEqual(status["name"], "Tree")
        self.assertAlmostEqual(status["energy"], 100)
        self.assertEqual(status["position_km"], 0)
        self.assertFalse(status["is_flying"])
        self.assertAlmostEqual(status["branch_span_m"], 5)

    def test_get_status_returns_copy(self):
        """TC-45: get_status возвращает новый словарь; изменение не влияет на объект."""
        tree = FlyingNewYearTree("Tree", 10, 5, 60, energy=100)
        status1 = tree.get_status()
        status2 = tree.get_status()
        self.assertIsNot(status1, status2)
        status1["energy"] = 999
        self.assertAlmostEqual(tree.get_status()["energy"], 100)

    # ---------- Иерархия исключений ----------

    def test_exception_hierarchy(self):
        """TC-46: Проверка иерархии исключений."""
        self.assertTrue(issubclass(NewYearTreeCannotMove, NewYearTreeError))
        self.assertTrue(issubclass(NewYearTreeNoStrength, NewYearTreeError))
        self.assertTrue(issubclass(NewYearTreeTooWide, NewYearTreeError))
        self.assertTrue(issubclass(NewYearTreeError, CrazyVehicleError))

    # ---------- Сценарные тесты ----------

    def test_scenario_delivery_over_snowy_city(self):
        """TC-47: Сценарий 5 «Доставка подарков над заснеженным городом»."""
        tree = FlyingNewYearTree("Сказка", 15, 8, 50, energy=100)
        self.assertEqual(tree.position_km, 0)
        self.assertFalse(tree.is_flying)

        tree.move(5, "air")
        self.assertTrue(tree.is_flying)
        self.assertAlmostEqual(tree.energy, 85)
        self.assertAlmostEqual(tree.position_km, 5)

        tree.move(10, "air")
        self.assertAlmostEqual(tree.energy, 55)
        self.assertAlmostEqual(tree.position_km, 15)

        self.assertTrue(tree.can_overcome("wall"))

        tree.move(2, "roof")
        self.assertFalse(tree.is_flying)
        self.assertAlmostEqual(tree.energy, 51)
        self.assertAlmostEqual(tree.position_km, 17)

        with self.assertRaises(NewYearTreeCannotMove):
            tree.move(1, "ground")

        tree.move(3, "air")
        self.assertAlmostEqual(tree.energy, 42)
        self.assertAlmostEqual(tree.position_km, 20)
        self.assertTrue(tree.is_flying)

        tree.refuel(30)
        self.assertAlmostEqual(tree.energy, 72)
        self.assertTrue(tree.is_flying)

        tree.move(10, "air")
        self.assertAlmostEqual(tree.energy, 42)
        self.assertAlmostEqual(tree.position_km, 30)
        self.assertTrue(tree.is_flying)

        self.assertAlmostEqual(tree.position_km, 30)
        self.assertAlmostEqual(tree.energy, 42)
        self.assertTrue(tree.is_flying)

    def test_scenario_night_obstacle_flight(self):
        """TC-48: Сценарий 6 «Ночной облёт препятствий»."""
        tree = FlyingNewYearTree("Полночь", 12, 4, 40, energy=60)

        tree.move(2, "air")
        self.assertTrue(tree.is_flying)
        self.assertAlmostEqual(tree.energy, 54)
        self.assertAlmostEqual(tree.position_km, 2)

        self.assertTrue(tree.can_overcome("tree"))
        self.assertTrue(tree.can_overcome("building"))

        with self.assertRaises(NewYearTreeTooWide):
            tree.can_overcome("narrow_passage")

        tree.move(1, "roof")
        self.assertFalse(tree.is_flying)
        self.assertAlmostEqual(tree.energy, 52)
        self.assertAlmostEqual(tree.position_km, 3)

        tree.move(5, "air")
        self.assertTrue(tree.is_flying)
        self.assertAlmostEqual(tree.energy, 37)
        self.assertAlmostEqual(tree.position_km, 8)

        self.assertAlmostEqual(tree.position_km, 8)
        self.assertAlmostEqual(tree.energy, 37)
        self.assertTrue(tree.is_flying)

    def test_scenario_emergency_roof_landing(self):
        """TC-49: Сценарий 7 «Аварийная посадка на крышу»."""
        tree = FlyingNewYearTree("Искра", 8, 2, 60, energy=10)

        # расчёт энергии не меняет состояние
        cost = tree.calculate_energy(2, "air")
        self.assertAlmostEqual(cost, 6)
        self.assertAlmostEqual(tree.energy, 10)
        self.assertEqual(tree.position_km, 0)

        # летит 2 км
        tree.move(2, "air")
        self.assertAlmostEqual(tree.energy, 4)
        self.assertAlmostEqual(tree.position_km, 2)
        self.assertTrue(tree.is_flying)

        # пытается лететь ещё 2 км — не хватает энергии
        with self.assertRaises(NewYearTreeNoStrength):
            tree.move(2, "air")
        # состояние не изменилось
        self.assertAlmostEqual(tree.energy, 4)
        self.assertAlmostEqual(tree.position_km, 2)
        self.assertTrue(tree.is_flying)

        # приземляется на крышу и едет 1 км
        tree.move(1, "roof")
        self.assertAlmostEqual(tree.energy, 2)
        self.assertAlmostEqual(tree.position_km, 3)
        self.assertFalse(tree.is_flying)

        # заправляется на 1000
        tree.refuel(1000)
        self.assertAlmostEqual(tree.energy, 100)

        self.assertAlmostEqual(tree.position_km, 3)
        self.assertAlmostEqual(tree.energy, 100)
        self.assertFalse(tree.is_flying)


if __name__ == "__main__":
    unittest.main()