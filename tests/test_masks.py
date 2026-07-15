from src.masks import get_mask_card_number, get_mask_account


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
        # Дефисы и пробелы — допустимы, маска строится
        assert get_mask_card_number("4276-1234-5678-9012") == "4276********9012"
        assert get_mask_card_number("4276 1234 5678 9012") == "4276********9012"

    def test_invalid_with_letters(self):
        # Буквы — недопустимы
        assert get_mask_card_number("abcd123456789012") is None
        assert get_mask_card_number("1234abcd56789012") is None


class TestGetMaskAccount:
    def test_valid_account(self):
        assert get_mask_account("40817810000001234567") is not None

    def test_none_account(self):
        assert get_mask_account(None) is None

    def test_empty_account(self):
        assert get_mask_account("") is None

    def test_short_account(self):
        assert get_mask_account("12345") is None
