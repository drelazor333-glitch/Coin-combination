import pytest
from app import get_coin_combination


class TestGetCoinCombination:
    """Test suite for the get_coin_combination function."""

    # Edge cases
    def test_zero_cents(self):
        """Test with 0 cents - should return all zeros."""
        assert get_coin_combination(0) == [0, 0, 0, 0]

    # ✅ КРИТИЧЕСКИЕ ТЕСТЫ - проверяют разные типы монет
    def test_return_only_pennies(self):
        """Test that function returns ONLY pennies for small amounts."""
        result = get_coin_combination(1)
        assert result == [1, 0, 0, 0]
        # ✅ Явно проверяем, что это пенни, а не другие монеты
        assert result[0] > 0, "Should have pennies"
        assert result[1] == 0, "Should NOT have nickels"
        assert result[2] == 0, "Should NOT have dimes"
        assert result[3] == 0, "Should NOT have quarters"

    def test_return_only_nickels(self):
        """Test that function can return ONLY nickels (different type)."""
        result = get_coin_combination(5)
        assert result == [0, 1, 0, 0]
        # ✅ Явно проверяем, что это ИМЕННО никели, а не пенни!
        assert result[1] > 0, "Should have nickels"
        assert result[0] == 0, "Should NOT have pennies"
        assert result[2] == 0, "Should NOT have dimes"
        assert result[3] == 0, "Should NOT have quarters"

    def test_return_only_dimes(self):
        """Test that function can return ONLY dimes (different type)."""
        result = get_coin_combination(10)
        assert result == [0, 0, 1, 0]
        # ✅ Явно проверяем, что это ИМЕННО дайм, а не пенни!
        assert result[2] > 0, "Should have dimes"
        assert result[0] == 0, "Should NOT have pennies"
        assert result[1] == 0, "Should NOT have nickels"
        assert result[3] == 0, "Should NOT have quarters"

    def test_return_only_quarters(self):
        """Test that function can return ONLY quarters (different type)."""
        result = get_coin_combination(25)
        assert result == [0, 0, 0, 1]
        # ✅ Явно проверяем, что это ИМЕННО квартали, а не пенни!
        assert result[3] > 0, "Should have quarters"
        assert result[0] == 0, "Should NOT have pennies"
        assert result[1] == 0, "Should NOT have nickels"
        assert result[2] == 0, "Should NOT have dimes"

    def test_return_only_one_type(self):
        """Test that function returns different single coin types in different cases."""
        # ✅ Проверяем, что в разных случаях возвращаются РАЗНЫЕ типы монет

        # Случай 1: только пенни
        result1 = get_coin_combination(2)
        assert result1[0] > 0, "For 2 cents should have pennies"
        assert sum(result1[1:]) == 0, "For 2 cents should NOT have other coins"

        # Случай 2: только никели
        result2 = get_coin_combination(5)
        assert result2[1] > 0, "For 5 cents should have nickels"
        assert result2[0] == 0 and result2[2] == 0 and result2[3] == 0, \
            "For 5 cents should NOT have pennies, dimes, or quarters"

        # Случай 3: только дайм
        result3 = get_coin_combination(10)
        assert result3[2] > 0, "For 10 cents should have dimes"
        assert result3[0] == 0 and result3[1] == 0 and result3[3] == 0, \
            "For 10 cents should NOT have pennies, nickels, or quarters"

        # Случай 4: только квартали
        result4 = get_coin_combination(25)
        assert result4[3] > 0, "For 25 cents should have quarters"
        assert result4[0] == 0 and result4[1] == 0 and result4[2] == 0, \
            "For 25 cents should NOT have pennies, nickels, or dimes"

    # Tests that verify COMBINATIONS of different coin types
    def test_returns_mixed_coins_pennies_nickels(self):
        """Test that function returns both pennies AND nickels."""
        result = get_coin_combination(6)
        assert result == [1, 1, 0, 0]
        assert result[0] > 0 and result[1] > 0

    def test_returns_mixed_coins_pennies_dimes(self):
        """Test that function returns both pennies AND dimes."""
        result = get_coin_combination(11)
        assert result == [1, 0, 1, 0]
        assert result[0] > 0 and result[2] > 0

    def test_returns_mixed_coins_nickels_dimes(self):
        """Test that function returns both nickels AND dimes."""
        result = get_coin_combination(15)
        assert result == [0, 1, 1, 0]
        assert result[1] > 0 and result[2] > 0

    def test_returns_mixed_coins_with_quarters(self):
        """Test that function returns quarters with other coins."""
        result = get_coin_combination(26)
        assert result == [1, 0, 0, 1]
        assert result[0] > 0 and result[3] > 0

    def test_returns_multiple_different_types(self):
        """Test that function can return 3+ different coin types."""
        result = get_coin_combination(17)
        assert result == [2, 1, 1, 0]
        assert result[0] > 0 and result[1] > 0 and result[2] > 0

    def test_returns_all_four_coin_types(self):
        """Test that function can return all 4 different coin types."""
        result = get_coin_combination(41)
        assert result == [1, 1, 1, 1]
        assert all(count > 0 for count in result)

    # Examples from problem statement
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

    # Boundary tests
    def test_four_cents_boundary(self):
        """Test 4 cents - maximum before needing a nickel."""
        assert get_coin_combination(4) == [4, 0, 0, 0]

    def test_nine_cents_boundary(self):
        """Test 9 cents - maximum before needing a dime."""
        assert get_coin_combination(9) == [4, 1, 0, 0]

    def test_nineteen_cents_boundary(self):
        """Test 19 cents - maximum before needing a quarter."""
        assert get_coin_combination(19) == [4, 1, 1, 0]

    def test_ninety_nine_cents(self):
        """Test 99 cents - near one dollar."""
        assert get_coin_combination(99) == [4, 0, 2, 3]

    def test_one_dollar(self):
        """Test 100 cents (1 dollar)."""
        assert get_coin_combination(100) == [0, 0, 0, 4]

    def test_larger_amount(self):
        """Test larger amount: 163 cents."""
        assert get_coin_combination(163) == [3, 0, 1, 6]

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
        ],
    )
    def test_various_amounts(self, cents, expected):
        """Parametrized test for comprehensive cent amounts."""
        assert get_coin_combination(cents) == expected
