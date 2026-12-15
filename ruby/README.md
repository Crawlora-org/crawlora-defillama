# Crawlora DefiLlama API client for Ruby (`crawlora-defillama`)

This Ruby gem calls Crawlora's hosted DefiLlama API at `https://api.crawlora.net/api/v1`. It exposes 27 endpoints covering chain and protocol TVL, fees, decentralized exchanges, stablecoins, token prices, and yield pools; it does not call or scrape DefiLlama directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-ruby-pricing)

## Install

```ruby
gem "crawlora-defillama"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/defillama"

client = Crawlora::Defillama::Client.new
result = client.request("defillama-chains", JSON.parse("{}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 27 API operations.

```ruby
client = Crawlora::Defillama::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported DefiLlama API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-defillama/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-defillama) for account setup, the API operation reference, and release history.
