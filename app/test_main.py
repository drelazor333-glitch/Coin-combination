import pytest
from app import get_coin_combination


class TestGetCoinCombination:
    """Test suite for the get_coin_combination function."""

    # Edge case
    def test_zero_cents(self):
        """Test with 0 cents - should return all zeros."""
        assert get_coin_combination(0) == [0, 0, 0, 0]

    # ✅ ЯВНЫЕ тесты для КАЖДОГО типа монет
    def test_returns_pennies_only(self):
        """Test that function returns pennies."""
        result = get_coin_combination(1)
        assert result == [1, 0, 0, 0]
        # Явно проверяем, что это пенни
        assert result[0] > 0
        assert result[1] == 0 and result[2] == 0 and result[3] == 0

    def test_returns_nickels_only(self):
        """Test that function returns nickels (DIFFERENT coin type)."""
        result = get_coin_combination(5)
        assert result == [0, 1, 0, 0]
        # Явно проверяем, что это НИКЕЛИ, а не пенни
        assert result[1] > 0
        assert result[0] == 0 and result[2] == 0 and result[3] == 0

    def test_returns_dimes_only(self):
        """Test that function returns dimes (DIFFERENT coin type)."""
        result = get_coin_combination(10)
        assert result == [0, 0, 1, 0]
        # Явно проверяем, что это ДАЙМ, а не пенни
        assert result[2] > 0
        assert result[0] == 0 and result[1] == 0 and result[3] == 0

    def test_returns_quarters_only(self):
        """Test that function returns quarters (DIFFERENT coin type)."""
        result = get_coin_combination(25)
        assert result == [0, 0, 0, 1]
        # Явно проверяем, что это КВАРТАЛ, а не пенни
        assert result[3] > 0
        assert result[0] == 0 and result[1] == 0 and result[2] == 0

    # ✅ ЯВНЫЕ тесты для комбинаций РАЗНЫХ типов монет
    def test_returns_different_coin_types_pennies_and_nickels(self):
        """Test that function returns DIFFERENT types: pennies AND nickels."""
        result = get_coin_combination(6)
        assert result == [1, 1, 0, 0]
        # Проверяем что есть ОБА типа монет
        assert result[0] > 0 and result[1] > 0
        assert result[2] == 0 and result[3] == 0

    def test_returns_different_coin_types_pennies_and_dimes(self):
        """Test that function returns DIFFERENT types: pennies AND dimes."""
        result = get_coin_combination(11)
        assert result == [1, 0, 1, 0]
        # Проверяем что есть ОБА типа монет
        assert result[0] > 0 and result[2] > 0
        assert result[1] == 0 and result[3] == 0

    def test_returns_different_coin_types_nickels_and_dimes(self):
        """Test that function returns DIFFERENT types: nickels AND dimes."""
        result = get_coin_combination(15)
        assert result == [0, 1, 1, 0]
        # Проверяем что есть ОБА типа монет
        assert result[1] > 0 and result[2] > 0
        assert result[0] == 0 and result[3] == 0

    def test_returns_different_coin_types_with_quarters(self):
        """Test that function returns DIFFERENT types with quarters."""
        result = get_coin_combination(26)
        assert result == [1, 0, 0, 1]
        # Проверяем что есть ОБА типа монет
        assert result[0] > 0 and result[3] > 0
        assert result[1] == 0 and result[2] == 0

    def test_returns_three_different_coin_types(self):
        """Test that function returns THREE DIFFERENT coin types."""
        result = get_coin_combination(17)
        assert result == [2, 1, 1, 0]
        # Проверяем что есть ТРИ разных типа монет
        assert result[0] > 0 and result[1] > 0 and result[2] > 0
        assert result[3] == 0

    def test_returns_all_four_different_coin_types(self):
        """Test that function returns all FOUR DIFFERENT coin types."""
        result = get_coin_combination(41)
        assert result == [1, 1, 1, 1]
        # Проверяем что есть ВСЕ ЧЕТЫРЕ типа монет
        assert all(count > 0 for count in result)

    # Примеры из условия задачи
    def test_example_1_cent(self):
        """Test example: 1 cent."""
        assert get_coin_combination(1) == [1, 0, 0, 0]

    def test_example_6_cents(self):
        """Test example: 6 cents."""
        assert get_coin_combination(6) == [1, 1, 0, 0]

    def test_example_17_cents(self):
        """Test example: 17 cents."""
        assert get_coin_combination(17) == [2, 1, 1, 0]

    def test_example_50_cents(self):
        """Test example: 50 cents."""
        assert get_coin_combination(50) == [0, 0, 0, 2]

    # Граничные случаи
    def test_boundary_4_cents(self):
        """Test 4 cents - maximum before nickel."""
        assert get_coin_combination(4) == [4, 0, 0, 0]

    def test_boundary_9_cents(self):
        """Test 9 cents - maximum before dime."""
        assert get_coin_combination(9) == [4, 1, 0, 0]

    def test_boundary_19_cents(self):
        """Test 19 cents - maximum before quarter."""
        assert get_coin_combination(19) == [4, 1, 1, 0]

    def test_boundary_99_cents(self):
        """Test 99 cents - near one dollar."""
        assert get_coin_combination(99) == [4, 0, 2, 3]

    def test_100_cents(self):
        """Test 100 cents (1 dollar)."""
        assert get_coin_combination(100) == [0, 0, 0, 4]

    # Параметризованные тесты
    @pytest.mark.parametrize(
        "cents,expected",
        [
            (0, [0, 0, 0, 0]),
            (1, [1, 0, 0, 0]),
            (5, [0, 1, 0, 0]),
            (10, [0, 0, 1, 0]),
            (25, [0, 0, 0, 1]),
            (6, [1, 1, 0, 0]),
            (11, [1, 0, 1, 0]),
            (15, [0, 1, 1, 0]),
            (17, [2, 1, 1, 0]),
            (26, [1, 0, 0, 1]),
            (41, [1, 1, 1, 1]),
            (50, [0, 0, 0, 2]),
            (99, [4, 0, 2, 3]),
            (100, [0, 0, 0, 4]),
            (163, [3, 0, 1, 6]),
        ],
    )
    def test_various_amounts(self, cents, expected):
        """Parametrized test for various cent amounts."""
        assert get_coin_combination(cents) == expected