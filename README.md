# build-fixer-sample-app

[![Checks](https://github.com/rajeev883/build-fixer-sample-app/actions/workflows/checks.yml/badge.svg?branch=main)](https://github.com/rajeev883/build-fixer-sample-app/actions/workflows/checks.yml)

A small shop API that is broken on purpose. It is the test object of [AI Build-Fixer](https://github.com/rajeev883/ai-build-fixer), an AI agent that reads a failed build, finds the cause and opens a pull request with a tested fix.

**Start with [the main project](https://github.com/rajeev883/ai-build-fixer).** This repository shows what the agent works on:

| What | Where |
| --- | --- |
| A broken build | [This failed run](https://github.com/rajeev883/build-fixer-sample-app/actions/runs/52417304893) of [pull request 3](https://github.com/rajeev883/build-fixer-sample-app/pull/3): the tax was calculated before the discount. The pull request is green now, because it holds the fix |
| The fix of the agent | [Pull request 4](https://github.com/rajeev883/build-fixer-sample-app/pull/4), merged by a person |
| 30 broken builds with known answers | [The branches `case/01` to `case/30`](https://github.com/rajeev883/build-fixer-sample-app/branches/all?query=case%2F). They measure how good the agent is, see [the evaluation](https://github.com/rajeev883/ai-build-fixer/blob/main/evaluation/README.md) |

The `main` branch should always be green. The broken builds are never merged into it, so red checks on other branches are normal here.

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

## License

[MIT](LICENSE)
