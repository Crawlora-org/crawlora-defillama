# Crawlora DefiLlama API client for PHP (`crawlora/defillama`)

This PHP package calls Crawlora's hosted DefiLlama API at `https://api.crawlora.net/api/v1`. It exposes 27 endpoints covering chain and protocol TVL, fees, decentralized exchanges, stablecoins, token prices, and yield pools. It does not call or scrape DefiLlama directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-php-pricing)

## Install

```sh
composer require crawlora/defillama
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Defillama\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("defillama-chains", []);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 27 API operations.

## Supported DefiLlama API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-defillama/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-defillama). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-defillama/blob/main/docs/usage.md).
