# DefiLlama clients for Crawlora

Official Crawlora client packages for the hosted DefiLlama API. Access 27 API endpoints covering chain and protocol TVL, fees, decentralized exchanges, stablecoins, token prices, and yield pools from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape DefiLlama locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by DefiLlama or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/defillama`](javascript/README.md)
- Python: [`crawlora-defillama`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-defillama`](go.mod)
- Ruby: [`crawlora-defillama`](ruby/README.md)
- Java: [`net.crawlora:crawlora-defillama:0.1.0`](java/README.md)
- PHP: [`crawlora/defillama`](php/README.md)
- Rust: [`crawlora-defillama`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 27 selected public DefiLlama API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
