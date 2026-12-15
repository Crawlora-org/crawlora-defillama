# Crawlora DefiLlama Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `27`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| defillama | `defillama.categories` | `defillama-categories` | `GET /defillama/categories` | none | `ApiKeyAuth` | `DefillamaCategoriesResponse` |  |
| defillama | `defillama.chains` | `defillama-chains` | `GET /defillama/chains` | none | `ApiKeyAuth` | `DefillamaChainsResponse` |  |
| defillama | `defillama.chain_tvl_history` | `defillama-chain-tvl-history` | `GET /defillama/chains/history` | none | `ApiKeyAuth` | `DefillamaChainTvlHistoryResponse` |  |
| defillama | `defillama.chain_history` | `defillama-chain-history` | `GET /defillama/chains/{chain}/history` | `chain` (path String required) | `ApiKeyAuth` | `DefillamaChainHistoryResponse` |  |
| defillama | `defillama.block` | `defillama-block` | `GET /defillama/coins/block/{chain}/{timestamp}` | `chain` (path String required)<br>`timestamp` (path i64 required) | `ApiKeyAuth` | `DefillamaBlockResponse` |  |
| defillama | `defillama.coin_chart` | `defillama-coin-chart` | `GET /defillama/coins/chart` | `coins` (query String required)<br>`start` (query i64)<br>`end` (query i64)<br>`span` (query i64)<br>`period` (query String enum{1m, 5m, 15m, 30m, 1h, 2h, 4h, 6h, 12h, 1d, 2d, 3d, 1w, 2w, 3w, 1M, 2M, 3M, 6M, 12M}) | `ApiKeyAuth` | `DefillamaCoinChartResponse` |  |
| defillama | `defillama.coin_percentage` | `defillama-coin-percentage` | `GET /defillama/coins/percentage` | `coins` (query String required)<br>`timestamp` (query i64)<br>`look_forward` (query bool)<br>`period` (query String enum{5m, 15m, 30m, 1h, 2h, 4h, 6h, 12h, 1d, 2d, 3d, 1w, 2w, 3w, 2M, 3M, 6M, 12M}) | `ApiKeyAuth` | `DefillamaCoinPercentageResponse` |  |
| defillama | `defillama.coin_prices` | `defillama-coin-prices` | `GET /defillama/coins/prices` | `coins` (query String required) | `ApiKeyAuth` | `DefillamaCoinPricesResponse` |  |
| defillama | `defillama.coin_prices_batch_history` | `defillama-coin-prices-batch-history` | `GET /defillama/coins/prices/batch` | `coins` (query String required) | `ApiKeyAuth` | `DefillamaCoinPricesBatchHistoryResponse` |  |
| defillama | `defillama.coin_prices_first` | `defillama-coin-prices-first` | `GET /defillama/coins/prices/first` | `coins` (query String required) | `ApiKeyAuth` | `DefillamaCoinPricesFirstResponse` |  |
| defillama | `defillama.coin_prices_historical` | `defillama-coin-prices-historical` | `GET /defillama/coins/prices/historical` | `coins` (query String required)<br>`timestamp` (query i64 required) | `ApiKeyAuth` | `DefillamaCoinPricesHistoricalResponse` |  |
| defillama | `defillama.dexs` | `defillama-dexs` | `GET /defillama/overview/dexs` | `chain` (query String) | `ApiKeyAuth` | `DefillamaDexsResponse` |  |
| defillama | `defillama.fees` | `defillama-fees` | `GET /defillama/overview/fees` | `chain` (query String)<br>`data_type` (query String enum{dailyFees, dailyRevenue, dailyHoldersRevenue, dailyProtocolRevenue, dailyUserFees, dailySupplySideRevenue, dailyBribesRevenue, dailyTokenTaxes, dailyAppFees, dailyAppRevenue}) | `ApiKeyAuth` | `DefillamaFeesResponse` |  |
| defillama | `defillama.open_interest` | `defillama-open-interest` | `GET /defillama/overview/open-interest` | `chain` (query String) | `ApiKeyAuth` | `DefillamaOpenInterestResponse` |  |
| defillama | `defillama.options` | `defillama-options` | `GET /defillama/overview/options` | `chain` (query String)<br>`data_type` (query String enum{dailyNotionalVolume, dailyPremiumVolume}) | `ApiKeyAuth` | `DefillamaOptionsResponse` |  |
| defillama | `defillama.protocol` | `defillama-protocol` | `GET /defillama/protocol/{slug}` | `slug` (path String required) | `ApiKeyAuth` | `DefillamaProtocolResponse` |  |
| defillama | `defillama.protocols` | `defillama-protocols` | `GET /defillama/protocols` | none | `ApiKeyAuth` | `DefillamaProtocolsResponse` |  |
| defillama | `defillama.stablecoin_chains` | `defillama-stablecoin-chains` | `GET /defillama/stablecoin/chains` | none | `ApiKeyAuth` | `DefillamaStablecoinChainsResponse` |  |
| defillama | `defillama.stablecoin_charts` | `defillama-stablecoin-charts` | `GET /defillama/stablecoin/charts` | `chain` (query String)<br>`stablecoin` (query i64) | `ApiKeyAuth` | `DefillamaStablecoinChartsResponse` |  |
| defillama | `defillama.stablecoin_prices` | `defillama-stablecoin-prices` | `GET /defillama/stablecoin/prices` | none | `ApiKeyAuth` | `DefillamaStablecoinPricesResponse` |  |
| defillama | `defillama.stablecoin` | `defillama-stablecoin` | `GET /defillama/stablecoin/{asset}` | `asset` (path i64 required)<br>`chain` (query String)<br>`start` (query i64)<br>`end` (query i64)<br>`include_bridged` (query bool) | `ApiKeyAuth` | `DefillamaStablecoinResponse` |  |
| defillama | `defillama.stablecoins` | `defillama-stablecoins` | `GET /defillama/stablecoins` | `include_prices` (query bool) | `ApiKeyAuth` | `DefillamaStablecoinsResponse` |  |
| defillama | `defillama.dex_summary` | `defillama-dex-summary` | `GET /defillama/summary/dexs/{slug}` | `slug` (path String required) | `ApiKeyAuth` | `DefillamaDexSummaryResponse` |  |
| defillama | `defillama.fee_summary` | `defillama-fee-summary` | `GET /defillama/summary/fees/{slug}` | `slug` (path String required)<br>`data_type` (query String enum{dailyFees, dailyRevenue, dailyHoldersRevenue, dailyProtocolRevenue, dailyUserFees, dailySupplySideRevenue, dailyBribesRevenue, dailyTokenTaxes, dailyAppFees, dailyAppRevenue}) | `ApiKeyAuth` | `DefillamaFeeSummaryResponse` |  |
| defillama | `defillama.options_summary` | `defillama-options-summary` | `GET /defillama/summary/options/{slug}` | `slug` (path String required)<br>`data_type` (query String enum{dailyNotionalVolume, dailyPremiumVolume}) | `ApiKeyAuth` | `DefillamaOptionsSummaryResponse` |  |
| defillama | `defillama.tvl` | `defillama-tvl` | `GET /defillama/tvl/{slug}` | `slug` (path String required) | `ApiKeyAuth` | `DefillamaTvlResponse` |  |
| defillama | `defillama.pool_chart` | `defillama-pool-chart` | `GET /defillama/yields/pool/{pool_id}` | `pool_id` (path String required) | `ApiKeyAuth` | `DefillamaPoolChartResponse` |  |
