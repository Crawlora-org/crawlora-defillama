# Crawlora DefiLlama JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `27`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| defillama | `defillama.categories` | `defillama-categories` | `GET /defillama/categories` | none | `ApiKeyAuth` | `DefillamaCategoriesResponse` |  |
| defillama | `defillama.chains` | `defillama-chains` | `GET /defillama/chains` | none | `ApiKeyAuth` | `DefillamaChainsResponse` |  |
| defillama | `defillama.chainTvlHistory` | `defillama-chain-tvl-history` | `GET /defillama/chains/history` | none | `ApiKeyAuth` | `DefillamaChainTvlHistoryResponse` |  |
| defillama | `defillama.chainHistory` | `defillama-chain-history` | `GET /defillama/chains/{chain}/history` | `chain` (path string required) | `ApiKeyAuth` | `DefillamaChainHistoryResponse` |  |
| defillama | `defillama.block` | `defillama-block` | `GET /defillama/coins/block/{chain}/{timestamp}` | `chain` (path string required)<br>`timestamp` (path number required) | `ApiKeyAuth` | `DefillamaBlockResponse` |  |
| defillama | `defillama.coinChart` | `defillama-coin-chart` | `GET /defillama/coins/chart` | `coins` (query string required)<br>`start` (query number)<br>`end` (query number)<br>`span` (query number)<br>`period` (query "1m" \| "5m" \| "15m" \| "30m" \| "1h" \| "2h" \| "4h" \| "6h" \| "12h" \| "1d" \| "2d" \| "3d" \| "1w" \| "2w" \| "3w" \| "1M" \| "2M" \| "3M" \| "6M" \| "12M") | `ApiKeyAuth` | `DefillamaCoinChartResponse` |  |
| defillama | `defillama.coinPercentage` | `defillama-coin-percentage` | `GET /defillama/coins/percentage` | `coins` (query string required)<br>`timestamp` (query number)<br>`look_forward` (query boolean)<br>`period` (query "5m" \| "15m" \| "30m" \| "1h" \| "2h" \| "4h" \| "6h" \| "12h" \| "1d" \| "2d" \| "3d" \| "1w" \| "2w" \| "3w" \| "2M" \| "3M" \| "6M" \| "12M") | `ApiKeyAuth` | `DefillamaCoinPercentageResponse` |  |
| defillama | `defillama.coinPrices` | `defillama-coin-prices` | `GET /defillama/coins/prices` | `coins` (query string required) | `ApiKeyAuth` | `DefillamaCoinPricesResponse` |  |
| defillama | `defillama.coinPricesBatchHistory` | `defillama-coin-prices-batch-history` | `GET /defillama/coins/prices/batch` | `coins` (query string required) | `ApiKeyAuth` | `DefillamaCoinPricesBatchHistoryResponse` |  |
| defillama | `defillama.coinPricesFirst` | `defillama-coin-prices-first` | `GET /defillama/coins/prices/first` | `coins` (query string required) | `ApiKeyAuth` | `DefillamaCoinPricesFirstResponse` |  |
| defillama | `defillama.coinPricesHistorical` | `defillama-coin-prices-historical` | `GET /defillama/coins/prices/historical` | `coins` (query string required)<br>`timestamp` (query number required) | `ApiKeyAuth` | `DefillamaCoinPricesHistoricalResponse` |  |
| defillama | `defillama.dexs` | `defillama-dexs` | `GET /defillama/overview/dexs` | `chain` (query string) | `ApiKeyAuth` | `DefillamaDexsResponse` |  |
| defillama | `defillama.fees` | `defillama-fees` | `GET /defillama/overview/fees` | `chain` (query string)<br>`data_type` (query "dailyFees" \| "dailyRevenue" \| "dailyHoldersRevenue" \| "dailyProtocolRevenue" \| "dailyUserFees" \| "dailySupplySideRevenue" \| "dailyBribesRevenue" \| "dailyTokenTaxes" \| "dailyAppFees" \| "dailyAppRevenue") | `ApiKeyAuth` | `DefillamaFeesResponse` |  |
| defillama | `defillama.openInterest` | `defillama-open-interest` | `GET /defillama/overview/open-interest` | `chain` (query string) | `ApiKeyAuth` | `DefillamaOpenInterestResponse` |  |
| defillama | `defillama.options` | `defillama-options` | `GET /defillama/overview/options` | `chain` (query string)<br>`data_type` (query "dailyNotionalVolume" \| "dailyPremiumVolume") | `ApiKeyAuth` | `DefillamaOptionsResponse` |  |
| defillama | `defillama.protocol` | `defillama-protocol` | `GET /defillama/protocol/{slug}` | `slug` (path string required) | `ApiKeyAuth` | `DefillamaProtocolResponse` |  |
| defillama | `defillama.protocols` | `defillama-protocols` | `GET /defillama/protocols` | none | `ApiKeyAuth` | `DefillamaProtocolsResponse` |  |
| defillama | `defillama.stablecoinChains` | `defillama-stablecoin-chains` | `GET /defillama/stablecoin/chains` | none | `ApiKeyAuth` | `DefillamaStablecoinChainsResponse` |  |
| defillama | `defillama.stablecoinCharts` | `defillama-stablecoin-charts` | `GET /defillama/stablecoin/charts` | `chain` (query string)<br>`stablecoin` (query number) | `ApiKeyAuth` | `DefillamaStablecoinChartsResponse` |  |
| defillama | `defillama.stablecoinPrices` | `defillama-stablecoin-prices` | `GET /defillama/stablecoin/prices` | none | `ApiKeyAuth` | `DefillamaStablecoinPricesResponse` |  |
| defillama | `defillama.stablecoin` | `defillama-stablecoin` | `GET /defillama/stablecoin/{asset}` | `asset` (path number required)<br>`chain` (query string)<br>`start` (query number)<br>`end` (query number)<br>`include_bridged` (query boolean) | `ApiKeyAuth` | `DefillamaStablecoinResponse` |  |
| defillama | `defillama.stablecoins` | `defillama-stablecoins` | `GET /defillama/stablecoins` | `include_prices` (query boolean) | `ApiKeyAuth` | `DefillamaStablecoinsResponse` |  |
| defillama | `defillama.dexSummary` | `defillama-dex-summary` | `GET /defillama/summary/dexs/{slug}` | `slug` (path string required) | `ApiKeyAuth` | `DefillamaDexSummaryResponse` |  |
| defillama | `defillama.feeSummary` | `defillama-fee-summary` | `GET /defillama/summary/fees/{slug}` | `slug` (path string required)<br>`data_type` (query "dailyFees" \| "dailyRevenue" \| "dailyHoldersRevenue" \| "dailyProtocolRevenue" \| "dailyUserFees" \| "dailySupplySideRevenue" \| "dailyBribesRevenue" \| "dailyTokenTaxes" \| "dailyAppFees" \| "dailyAppRevenue") | `ApiKeyAuth` | `DefillamaFeeSummaryResponse` |  |
| defillama | `defillama.optionsSummary` | `defillama-options-summary` | `GET /defillama/summary/options/{slug}` | `slug` (path string required)<br>`data_type` (query "dailyNotionalVolume" \| "dailyPremiumVolume") | `ApiKeyAuth` | `DefillamaOptionsSummaryResponse` |  |
| defillama | `defillama.tvl` | `defillama-tvl` | `GET /defillama/tvl/{slug}` | `slug` (path string required) | `ApiKeyAuth` | `DefillamaTvlResponse` |  |
| defillama | `defillama.poolChart` | `defillama-pool-chart` | `GET /defillama/yields/pool/{pool_id}` | `pool_id` (path string required) | `ApiKeyAuth` | `DefillamaPoolChartResponse` |  |
