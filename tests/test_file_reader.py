from unittest.mock import patch, mock_open
import pandas as pd

from src.file_reader import read_operations_from_csv
from src.file_reader import read_operations_from_excel


@patch(
    "src.file_reader.open",
    new_callable=mock_open,
    read_data=(
        "date,amount,currency\n"
        "2024-01-01,100,RUB\n"
        "2024-01-02,200,USD"
    ),
)
@patch("csv.DictReader")
def test_read_operations_from_csv_uses_mock(mock_dict_reader, mock_open_func):
    mock_dict_reader.return_value = [
        {"date": "2024-01-01", "amount": "100", "currency": "RUB"},
        {"date": "2024-01-02", "amount": "200", "currency": "USD"},
    ]

    result = read_operations_from_csv("dummy.csv")

    assert isinstance(result, list)
    assert len(result) == 2
    assert result[0]["amount"] == "100"
    assert mock_open_func.called
    assert mock_dict_reader.called


@patch("pandas.read_excel")
def test_read_operations_from_excel_uses_mock(mock_read_excel):
    mock_df = pd.DataFrame([
        {"date": "2024-01-01", "amount": 100, "currency": "RUB"},
        {"date": "2024-01-02", "amount": 200, "currency": "USD"},
    ])
    mock_read_excel.return_value = mock_df

    result = read_operations_from_excel("dummy.xlsx")

    assert isinstance(result, list)
    assert len(result) == 2
    assert result[0]["amount"] == 100
    assert mock_read_excel.called
