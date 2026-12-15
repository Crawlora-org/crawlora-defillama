# crawlora-defillama — DefiLlama API client for Python

Python client for Crawlora's hosted DefiLlama API. It exposes 27 API endpoints covering chain and protocol TVL, fees, decentralized exchanges, stablecoins, token prices, and yield pools. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-python-homepage); the package does not run a browser or scrape
DefiLlama locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
DefiLlama or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-python-pricing)

## Install

```sh
python -m pip install crawlora-defillama
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_defillama import DefiLlamaClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with DefiLlamaClient(api_key=api_key) as client:
    result_1 = client.chains()
    print(result_1)
    result_2 = client.chain_history(chain='Ethereum')
    print(result_2)
```

The package also exports `Client` as an alias for `DefiLlamaClient`. Operation
methods are available directly in snake_case and through the `defillama`
group. The async package client is `AsyncDefiLlamaClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-defillama/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-defillama/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_defillama import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.chains()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-defillama/blob/main/examples/python.py) for a complete usage example.

## Supported DefiLlama API endpoints

This package exposes every route below through direct snake_case methods and the `defillama` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-defillama/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/defillama/categories` | `defillama-categories` | List DefiLlama protocol categories |
| `GET` | `/defillama/chains` | `defillama-chains` | List DefiLlama chains |
| `GET` | `/defillama/chains/history` | `defillama-chain-tvl-history` | All-chain TVL history |
| `GET` | `/defillama/chains/{chain}/history` | `defillama-chain-history` | One chain's TVL history |
| `GET` | `/defillama/coins/block/{chain}/{timestamp}` | `defillama-block` | Closest block to a timestamp |
| `GET` | `/defillama/coins/chart` | `defillama-coin-chart` | Coin price chart |
| `GET` | `/defillama/coins/percentage` | `defillama-coin-percentage` | Coin percentage change |
| `GET` | `/defillama/coins/prices` | `defillama-coin-prices` | Current coin prices |
| `GET` | `/defillama/coins/prices/batch` | `defillama-coin-prices-batch-history` | Batch historical coin prices |
| `GET` | `/defillama/coins/prices/first` | `defillama-coin-prices-first` | Earliest coin prices |
| `GET` | `/defillama/coins/prices/historical` | `defillama-coin-prices-historical` | Historical coin prices |
| `GET` | `/defillama/overview/dexs` | `defillama-dexs` | DEX volume overview |
| `GET` | `/defillama/overview/fees` | `defillama-fees` | Fees and revenue overview |
| `GET` | `/defillama/overview/open-interest` | `defillama-open-interest` | Perpetual open-interest overview |
| `GET` | `/defillama/overview/options` | `defillama-options` | Options venue volume overview |
| `GET` | `/defillama/protocol/{slug}` | `defillama-protocol` | Get a DefiLlama protocol |
| `GET` | `/defillama/protocols` | `defillama-protocols` | List DefiLlama protocols |
| `GET` | `/defillama/stablecoin/chains` | `defillama-stablecoin-chains` | Stablecoin market caps per chain |
| `GET` | `/defillama/stablecoin/charts` | `defillama-stablecoin-charts` | Stablecoin market-cap history |
| `GET` | `/defillama/stablecoin/prices` | `defillama-stablecoin-prices` | Historical stablecoin prices |
| `GET` | `/defillama/stablecoin/{asset}` | `defillama-stablecoin` | Get one DefiLlama stablecoin |
| `GET` | `/defillama/stablecoins` | `defillama-stablecoins` | List DefiLlama stablecoins |
| `GET` | `/defillama/summary/dexs/{slug}` | `defillama-dex-summary` | One DEX protocol's volume summary |
| `GET` | `/defillama/summary/fees/{slug}` | `defillama-fee-summary` | One protocol's fee and revenue summary |
| `GET` | `/defillama/summary/options/{slug}` | `defillama-options-summary` | One options venue's volume summary |
| `GET` | `/defillama/tvl/{slug}` | `defillama-tvl` | Get current protocol TVL |
| `GET` | `/defillama/yields/pool/{pool_id}` | `defillama-pool-chart` | Yield pool history |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
