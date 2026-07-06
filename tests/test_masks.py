from src.masks import get_mask_card_number


class TestGetMaskCardNumber:
    def test_valid_card(self):
        assert get_mask_card_number("4276123456789012") == "4276********9012"


    def test_invalid_card(self):
        assert get_mask_card_number(None) is None
