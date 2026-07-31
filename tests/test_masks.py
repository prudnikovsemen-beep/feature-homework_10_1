import pytest

from src.masks import get_mask_account, get_mask_card_number, mask_card_number


class TestGetMaskCardNumber:
    def test_valid_card(self):
        assert get_mask_card_number("4276123456789012") == "4276********9012"

    def test_none_input(self):
        assert get_mask_card_number(None) is None

    def test_empty_string(self):
        assert get_mask_card_number("") is None

    def test_short_card_number(self):
        assert get_mask_card_number("1234567890123") is None

    def test_long_card_number(self):
        assert get_mask_card_number("12345678901234567890") is None

    def test_card_with_separators(self):
        assert get_mask_card_number("4276-1234-5678-9012") == "4276********9012"
        assert get_mask_card_number("4276 1234 5678 9012") == "4276********9012"

    def test_invalid_with_letters(self):
        assert get_mask_card_number("abcd123456789012") is None
        assert get_mask_card_number("1234abcd56789012") is None

    def test_very_short_number(self):
        assert get_mask_card_number("123") is None

    def test_number_with_other_special_chars(self):
        assert get_mask_card_number("4276@1234@5678@9012") == "4276********9012"

    def test_card_with_letters_and_special_chars(self):
        assert get_mask_card_number("abcd@1234@5678@9012") is None

    def test_card_only_special_chars(self):
        assert get_mask_card_number("@#$%") is None

    def test_card_mixed_letters_and_specials(self):
        assert get_mask_card_number("ab@cd#ef") is None

    def test_card_spaces_and_letters(self):
        assert get_mask_card_number("ab cd ef") is None

    def test_card_only_spaces(self):
        assert get_mask_card_number("      ") is None


class TestGetMaskAccount:
    def test_valid_account(self):
        result = get_mask_account("40817810000001234567")
        assert result is not None
        assert len(result) <= 20
        assert "****" in result

    def test_none_account(self):
        assert get_mask_account(None) is None

    def test_empty_account(self):
        assert get_mask_account("") is None

    def test_short_account(self):
        assert get_mask_account("12345") is None

    def test_account_with_spaces(self):
        result = get_mask_account("40817 8100 0000 12345")
        assert result is not None
        assert len(result) <= 20
        assert "****" in result

    def test_account_with_special_chars(self):
        result = get_mask_account("40817@8100@0000@12345")
        assert result is not None
        assert "****" in result

    def test_account_only_special_chars(self):
        assert get_mask_account("@#$%") is None

    def test_account_mixed_letters_and_specials(self):
        assert get_mask_account("ab@cd#ef") is None

    def test_account_spaces_and_letters(self):
        assert get_mask_account("ab cd ef") is None

    def test_account_only_spaces(self):
        assert get_mask_account("      ") is None


class TestMaskCardNumber:
    """Тесты для mask_card_number — отдельной функции с другой логикой"""

    def test_valid_card_simple_mask(self):
        # Обычная строка: маскируем всё кроме последних 4 символов
        assert mask_card_number("1234567890123456") == "************3456"

    def test_short_card_raises(self):
        with pytest.raises(ValueError):
            mask_card_number("123")

    def test_empty_card_raises(self):
        with pytest.raises(ValueError):
            mask_card_number("")

    def test_none_raises(self):
        with pytest.raises(ValueError):
            mask_card_number(None)  # type: ignore

    def test_special_chars_kept(self):
        # Функция маскирует всю строку до последних 4 символов, спецсимволы остаются как есть
        assert mask_card_number("1234-5678-9012-3456") == "***************3456"
        assert mask_card_number("1234 5678 9012 3456") == "***************3456"
