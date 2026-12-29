"""Settings that can be changed with environment variables, such as SHOP_TAX_PERCENT."""

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict

from sample_shop.pricing import MAX_PERCENT


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="SHOP_")

    tax_percent: int = Field(default=18, ge=0, le=MAX_PERCENT)
    discount_percent: int = Field(default=10, ge=0, le=MAX_PERCENT)
    # An order gets the discount when its subtotal reaches this amount.
    discount_from_paise: int = Field(default=100_000, ge=0)
