class CrazyVehicleError(Exception):
    """Базовое исключение для всех безумных транспортных средств."""


class NewYearTreeError(CrazyVehicleError):
    """Базовое исключение для новогодней елки."""


class NewYearTreeCannotMove(NewYearTreeError):
    """Елка не умеет двигаться по земле."""


class NewYearTreeNoStrength(NewYearTreeError):
    """Недостаточно энергии для перемещения."""


class NewYearTreeTooWide(NewYearTreeError):
    """Проход слишком узкий для размаха ветвей."""


def _check_number(value, name):
    """Проверяет, что значение — int или float (но не bool)."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a number")


class FlyingNewYearTree:
    """Летающая новогодняя елка «Сказка»."""

    def __init__(self, name, height_m, branch_span_m, max_speed_kmh, energy=100.0):
        if not isinstance(name, str):
            raise TypeError("name must be str")
        if not name:
            raise ValueError("name must not be empty")

        _check_number(height_m, "height_m")
        if height_m <= 0:
            raise ValueError("height must be positive")

        _check_number(branch_span_m, "branch_span_m")
        if branch_span_m <= 0:
            raise ValueError("branch span must be positive")

        _check_number(max_speed_kmh, "max_speed_kmh")
        if max_speed_kmh <= 0:
            raise ValueError("max speed must be positive")

        _check_number(energy, "energy")
        if energy < 0 or energy > 100:
            raise ValueError("energy must be between 0 and 100")

        self._name = name
        self._height_m = float(height_m)
        self._branch_span_m = float(branch_span_m)
        self._max_speed_kmh = float(max_speed_kmh)
        self._energy = float(energy)
        self._position_km = 0.0
        self._is_flying = False

    @property
    def name(self):
        return self._name

    @property
    def height_m(self):
        return self._height_m

    @property
    def branch_span_m(self):
        return self._branch_span_m

    @property
    def max_speed_kmh(self):
        return self._max_speed_kmh

    @property
    def energy(self):
        return self._energy

    @property
    def position_km(self):
        return self._position_km

    @property
    def is_flying(self):
        return self._is_flying

    def move(self, distance_km, terrain):
        _check_number(distance_km, "distance_km")
        if distance_km <= 0:
            raise ValueError("distance must be positive")

        if terrain not in ("air", "roof", "ground"):
            raise ValueError(f"unknown terrain: {terrain!r}")

        if terrain == "ground":
            raise NewYearTreeCannotMove("New Year tree cannot move on ground")

        if terrain == "air":
            required = distance_km * 3
            speed = self._max_speed_kmh
        else:  # roof
            required = distance_km * 2
            speed = self._max_speed_kmh * 0.3

        if self._energy < required:
            raise NewYearTreeNoStrength(
                f"not enough energy: required {required}, have {self._energy}"
            )

        time = distance_km / speed
        self._position_km += distance_km
        self._energy -= required
        self._is_flying = (terrain == "air")
        return time

    def can_overcome(self, obstacle):
        if obstacle not in ("wall", "tree", "building", "narrow_passage"):
            raise ValueError(f"unknown obstacle: {obstacle!r}")

        if obstacle == "wall":
            return self._is_flying
        if obstacle == "tree":
            return self._branch_span_m > 3
        if obstacle == "building":
            return self._height_m > 10
        # narrow_passage
        if self._branch_span_m > 3:
            raise NewYearTreeTooWide("passage too narrow for branch span")
        return True

    def calculate_energy(self, distance_km, terrain):
        _check_number(distance_km, "distance_km")
        if distance_km <= 0:
            raise ValueError("distance must be positive")

        if terrain not in ("air", "roof"):
            raise ValueError(f"unknown terrain: {terrain!r}")

        if terrain == "air":
            return distance_km * 3
        return distance_km * 2

    def refuel(self, amount):
        _check_number(amount, "amount")
        if amount <= 0:
            raise ValueError("amount must be positive")

        self._energy = min(100.0, self._energy + amount)

    def get_status(self):
        return {
            "name": self._name,
            "energy": self._energy,
            "position_km": self._position_km,
            "is_flying": self._is_flying,
            "branch_span_m": self._branch_span_m,
        }