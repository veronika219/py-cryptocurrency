from unittest.mock import patch

import pytest

from app.main import cryptocurrency_action

@pytest.fixture
def mock_prediction():
    with patch("app.main.get_exchange_rate_prediction") as mock:
        yield mock


@pytest.mark.parametrize(
    "exchange_rate, expected",
    [
        pytest.param(1.05, "Do nothing", id="upper bound"),
        pytest.param(0.95, "Do nothing", id="lower bound"),
        pytest.param(1.06, "Buy more cryptocurrency",  id="above upper bound"),
        pytest.param(0.94, "Sell all your cryptocurrency", id="below lower bound"),

    ]
)
def test_cryptocurrency_action(mock_prediction, exchange_rate, expected):
    mock_prediction.return_value = exchange_rate
    assert cryptocurrency_action(1) == expected
