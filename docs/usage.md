# DefiLlama API endpoint reference and client usage

This reference lists all 27 public DefiLlama API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/defillama`, `crawlora-defillama`, and `crawlora-defillama` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape DefiLlama locally; Crawlora is independent from and not endorsed by DefiLlama or its owners.

The package tracks the public API contract revision `sha256:282801ad79f90d03937a6d877d8ed1636dc634928c23f596afc7f4c2479ce227` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `defillama`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `block` | `block` | `defillama.block` | `GET /defillama/coins/block/{chain}/{timestamp}` | `chain` (path, required), `timestamp` (path, required) | Closest block to a timestamp |
| `categories` | `categories` | `defillama.categories` | `GET /defillama/categories` | — | List DefiLlama protocol categories |
| `chainHistory` | `chain_history` | `defillama.chain_history` | `GET /defillama/chains/{chain}/history` | `chain` (path, required) | One chain's TVL history |
| `chains` | `chains` | `defillama.chains` | `GET /defillama/chains` | — | List DefiLlama chains |
| `chainTvlHistory` | `chain_tvl_history` | `defillama.chain_tvl_history` | `GET /defillama/chains/history` | — | All-chain TVL history |
| `coinChart` | `coin_chart` | `defillama.coin_chart` | `GET /defillama/coins/chart` | `coins` (query, required), `start` (query, optional), `end` (query, optional), `span` (query, optional), `period` (query, optional; values: `1m`, `5m`, `15m`, `30m`, `1h`, `2h`, `4h`, `6h`, `12h`, `1d`, `2d`, `3d`, `1w`, `2w`, `3w`, `1M`, `2M`, `3M`, `6M`, `12M`) | Coin price chart |
| `coinPercentage` | `coin_percentage` | `defillama.coin_percentage` | `GET /defillama/coins/percentage` | `coins` (query, required), `timestamp` (query, optional), `look_forward` (query, optional), `period` (query, optional; values: `5m`, `15m`, `30m`, `1h`, `2h`, `4h`, `6h`, `12h`, `1d`, `2d`, `3d`, `1w`, `2w`, `3w`, `2M`, `3M`, `6M`, `12M`) | Coin percentage change |
| `coinPrices` | `coin_prices` | `defillama.coin_prices` | `GET /defillama/coins/prices` | `coins` (query, required) | Current coin prices |
| `coinPricesBatchHistory` | `coin_prices_batch_history` | `defillama.coin_prices_batch_history` | `GET /defillama/coins/prices/batch` | `coins` (query, required) | Batch historical coin prices |
| `coinPricesFirst` | `coin_prices_first` | `defillama.coin_prices_first` | `GET /defillama/coins/prices/first` | `coins` (query, required) | Earliest coin prices |
| `coinPricesHistorical` | `coin_prices_historical` | `defillama.coin_prices_historical` | `GET /defillama/coins/prices/historical` | `coins` (query, required), `timestamp` (query, required) | Historical coin prices |
| `dexs` | `dexs` | `defillama.dexs` | `GET /defillama/overview/dexs` | `chain` (query, optional) | DEX volume overview |
| `dexSummary` | `dex_summary` | `defillama.dex_summary` | `GET /defillama/summary/dexs/{slug}` | `slug` (path, required) | One DEX protocol's volume summary |
| `fees` | `fees` | `defillama.fees` | `GET /defillama/overview/fees` | `chain` (query, optional), `data_type` (query, optional; values: `dailyFees`, `dailyRevenue`, `dailyHoldersRevenue`, `dailyProtocolRevenue`, `dailyUserFees`, `dailySupplySideRevenue`, `dailyBribesRevenue`, `dailyTokenTaxes`, `dailyAppFees`, `dailyAppRevenue`) | Fees and revenue overview |
| `feeSummary` | `fee_summary` | `defillama.fee_summary` | `GET /defillama/summary/fees/{slug}` | `slug` (path, required), `data_type` (query, optional; values: `dailyFees`, `dailyRevenue`, `dailyHoldersRevenue`, `dailyProtocolRevenue`, `dailyUserFees`, `dailySupplySideRevenue`, `dailyBribesRevenue`, `dailyTokenTaxes`, `dailyAppFees`, `dailyAppRevenue`) | One protocol's fee and revenue summary |
| `openInterest` | `open_interest` | `defillama.open_interest` | `GET /defillama/overview/open-interest` | `chain` (query, optional) | Perpetual open-interest overview |
| `options` | `options` | `defillama.options` | `GET /defillama/overview/options` | `chain` (query, optional), `data_type` (query, optional; values: `dailyNotionalVolume`, `dailyPremiumVolume`) | Options venue volume overview |
| `optionsSummary` | `options_summary` | `defillama.options_summary` | `GET /defillama/summary/options/{slug}` | `slug` (path, required), `data_type` (query, optional; values: `dailyNotionalVolume`, `dailyPremiumVolume`) | One options venue's volume summary |
| `poolChart` | `pool_chart` | `defillama.pool_chart` | `GET /defillama/yields/pool/{pool_id}` | `pool_id` (path, required) | Yield pool history |
| `protocol` | `protocol` | `defillama.protocol` | `GET /defillama/protocol/{slug}` | `slug` (path, required) | Get a DefiLlama protocol |
| `protocols` | `protocols` | `defillama.protocols` | `GET /defillama/protocols` | — | List DefiLlama protocols |
| `stablecoin` | `stablecoin` | `defillama.stablecoin` | `GET /defillama/stablecoin/{asset}` | `asset` (path, required), `chain` (query, optional), `start` (query, optional), `end` (query, optional), `include_bridged` (query, optional) | Get one DefiLlama stablecoin |
| `stablecoinChains` | `stablecoin_chains` | `defillama.stablecoin_chains` | `GET /defillama/stablecoin/chains` | — | Stablecoin market caps per chain |
| `stablecoinCharts` | `stablecoin_charts` | `defillama.stablecoin_charts` | `GET /defillama/stablecoin/charts` | `chain` (query, optional), `stablecoin` (query, optional) | Stablecoin market-cap history |
| `stablecoinPrices` | `stablecoin_prices` | `defillama.stablecoin_prices` | `GET /defillama/stablecoin/prices` | — | Historical stablecoin prices |
| `stablecoins` | `stablecoins` | `defillama.stablecoins` | `GET /defillama/stablecoins` | `include_prices` (query, optional) | List DefiLlama stablecoins |
| `tvl` | `tvl` | `defillama.tvl` | `GET /defillama/tvl/{slug}` | `slug` (path, required) | Get current protocol TVL |

## Client forms

- JavaScript: import `DefiLlamaClient` (also exported as `Client`) from `@crawlora-org/defillama`; use `new DefiLlamaClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `DefiLlamaClient` (also exported as `Client`) from `crawlora_defillama`; use `with DefiLlamaClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncDefiLlamaClient`, used with `async with` and `await`.
- Rust: add `crawlora-defillama` with Cargo; import `Client` and the generated operation parameter struct, then call `client.defillama.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-defillama/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
