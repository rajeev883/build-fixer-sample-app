import pytest
from pydantic import ValidationError

from sample_shop.settings import Settings


def test_environment_variable_changes_a_setting(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("SHOP_TAX_PERCENT", "5")

    assert Settings().tax_percent == 5


@pytest.mark.parametrize("value", ["-1", "101", "eighteen"])
def test_wrong_tax_is_rejected(monkeypatch: pytest.MonkeyPatch, value: str) -> None:
    monkeypatch.setenv("SHOP_TAX_PERCENT", value)

    with pytest.raises(ValidationError, match="tax_percent"):
        Settings()
