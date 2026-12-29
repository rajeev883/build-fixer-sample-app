# build-fixer-sample-app

A tiny shop API that we break on purpose. [AI Build-Fixer](https://github.com/rajeev883/ai-build-fixer) is an AI agent that will read the failed builds of this app, find the cause and suggest a fix.

The `main` branch should always be green. Broken builds live on other branches and are never merged.

## What the app does

| Address | What it does |
| --- | --- |
| `GET /health` | Says that the app is running |
| `GET /products` | Lists the products |
| `POST /quotes` | Works out the price of an order, with discount and tax |
| `GET /shipping` | Works out what it costs to send an order |

Prices are in paise (100 paise = 1 rupee). Products are kept in memory, so there is no database.

The folder `src/sample_shop/` also has small parts that the API does not use yet: coupons, stock, receipts, sales reports and a cache. Each one has its own tests.

## Checks

Every pull request, and every push to a branch that starts with `case/`, runs four checks on GitHub Actions:

| Check | What it finds |
| --- | --- |
| Lint | Mistakes and untidy code (Ruff) |
| Types | Wrong types (mypy) |
| Tests | Wrong behaviour (pytest) |
| Docker image | An image that does not build, or an app that does not start in it |

## Run it on your computer

This is optional, because GitHub runs the checks. You need [uv](https://docs.astral.sh/uv/getting-started/installation/), which installs the right Python version and libraries.

```
uv run uvicorn sample_shop.main:app --reload
```

Then open <http://localhost:8000/docs> to try the API in the browser. Press `Ctrl+C` to stop it.

To run the checks:

```
uv run ruff check
uv run ruff format --check
uv run mypy
uv run pytest
```

## Settings

All settings are optional. A wrong value stops the app when it starts.

| Environment variable | Default | Meaning |
| --- | --- | --- |
| `SHOP_TAX_PERCENT` | 18 | Tax added to each order |
| `SHOP_DISCOUNT_PERCENT` | 10 | Discount on large orders |
| `SHOP_DISCOUNT_FROM_PAISE` | 100000 | Subtotal at which the discount starts |
| `SHOP_MAX_QUANTITY` | 100 | Most pieces in one order |
