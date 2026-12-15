from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelDefillamaDefiLlamaResponseDoc = TypedDict('ModelDefillamaDefiLlamaResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'msg': NotRequired[str],
}, total=False)

DefillamaCategoriesResponse = ModelDefillamaDefiLlamaResponseDoc
DefillamaCategoriesParams = TypedDict('DefillamaCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DefillamaChainsResponse = ModelDefillamaDefiLlamaResponseDoc
DefillamaChainsParams = TypedDict('DefillamaChainsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DefillamaChainTvlHistoryResponse = ModelDefillamaDefiLlamaResponseDoc
DefillamaChainTvlHistoryParams = TypedDict('DefillamaChainTvlHistoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DefillamaChainHistoryResponse = ModelDefillamaDefiLlamaResponseDoc
DefillamaChainHistoryParams = TypedDict('DefillamaChainHistoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'chain': Required[str],
}, total=False)

DefillamaBlockResponse = ModelDefillamaDefiLlamaResponseDoc
DefillamaBlockParams = TypedDict('DefillamaBlockParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'chain': Required[str],
    'timestamp': Required[int],
}, total=False)

DefillamaCoinChartResponse = ModelDefillamaDefiLlamaResponseDoc
DefillamaCoinChartParams = TypedDict('DefillamaCoinChartParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'coins': Required[str],
    'start': NotRequired[int],
    'end': NotRequired[int],
    'span': NotRequired[int],
    'period': NotRequired[Literal['1m', '5m', '15m', '30m', '1h', '2h', '4h', '6h', '12h', '1d', '2d', '3d', '1w', '2w', '3w', '1M', '2M', '3M', '6M', '12M']],
}, total=False)

DefillamaCoinPercentageResponse = ModelDefillamaDefiLlamaResponseDoc
DefillamaCoinPercentageParams = TypedDict('DefillamaCoinPercentageParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'coins': Required[str],
    'timestamp': NotRequired[int],
    'look_forward': NotRequired[bool],
    'period': NotRequired[Literal['5m', '15m', '30m', '1h', '2h', '4h', '6h', '12h', '1d', '2d', '3d', '1w', '2w', '3w', '2M', '3M', '6M', '12M']],
}, total=False)

DefillamaCoinPricesResponse = ModelDefillamaDefiLlamaResponseDoc
DefillamaCoinPricesParams = TypedDict('DefillamaCoinPricesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'coins': Required[str],
}, total=False)

DefillamaCoinPricesBatchHistoryResponse = ModelDefillamaDefiLlamaResponseDoc
DefillamaCoinPricesBatchHistoryParams = TypedDict('DefillamaCoinPricesBatchHistoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'coins': Required[str],
}, total=False)

DefillamaCoinPricesFirstResponse = ModelDefillamaDefiLlamaResponseDoc
DefillamaCoinPricesFirstParams = TypedDict('DefillamaCoinPricesFirstParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'coins': Required[str],
}, total=False)

DefillamaCoinPricesHistoricalResponse = ModelDefillamaDefiLlamaResponseDoc
DefillamaCoinPricesHistoricalParams = TypedDict('DefillamaCoinPricesHistoricalParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'coins': Required[str],
    'timestamp': Required[int],
}, total=False)

DefillamaDexsResponse = ModelDefillamaDefiLlamaResponseDoc
DefillamaDexsParams = TypedDict('DefillamaDexsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'chain': NotRequired[str],
}, total=False)

DefillamaFeesResponse = ModelDefillamaDefiLlamaResponseDoc
DefillamaFeesParams = TypedDict('DefillamaFeesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'chain': NotRequired[str],
    'data_type': NotRequired[Literal['dailyFees', 'dailyRevenue', 'dailyHoldersRevenue', 'dailyProtocolRevenue', 'dailyUserFees', 'dailySupplySideRevenue', 'dailyBribesRevenue', 'dailyTokenTaxes', 'dailyAppFees', 'dailyAppRevenue']],
}, total=False)

DefillamaOpenInterestResponse = ModelDefillamaDefiLlamaResponseDoc
DefillamaOpenInterestParams = TypedDict('DefillamaOpenInterestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'chain': NotRequired[str],
}, total=False)

DefillamaOptionsResponse = ModelDefillamaDefiLlamaResponseDoc
DefillamaOptionsParams = TypedDict('DefillamaOptionsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'chain': NotRequired[str],
    'data_type': NotRequired[Literal['dailyNotionalVolume', 'dailyPremiumVolume']],
}, total=False)

DefillamaProtocolResponse = ModelDefillamaDefiLlamaResponseDoc
DefillamaProtocolParams = TypedDict('DefillamaProtocolParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

DefillamaProtocolsResponse = ModelDefillamaDefiLlamaResponseDoc
DefillamaProtocolsParams = TypedDict('DefillamaProtocolsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DefillamaStablecoinChainsResponse = ModelDefillamaDefiLlamaResponseDoc
DefillamaStablecoinChainsParams = TypedDict('DefillamaStablecoinChainsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DefillamaStablecoinChartsResponse = ModelDefillamaDefiLlamaResponseDoc
DefillamaStablecoinChartsParams = TypedDict('DefillamaStablecoinChartsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'chain': NotRequired[str],
    'stablecoin': NotRequired[int],
}, total=False)

DefillamaStablecoinPricesResponse = ModelDefillamaDefiLlamaResponseDoc
DefillamaStablecoinPricesParams = TypedDict('DefillamaStablecoinPricesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DefillamaStablecoinResponse = ModelDefillamaDefiLlamaResponseDoc
DefillamaStablecoinParams = TypedDict('DefillamaStablecoinParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'asset': Required[int],
    'chain': NotRequired[str],
    'start': NotRequired[int],
    'end': NotRequired[int],
    'include_bridged': NotRequired[bool],
}, total=False)

DefillamaStablecoinsResponse = ModelDefillamaDefiLlamaResponseDoc
DefillamaStablecoinsParams = TypedDict('DefillamaStablecoinsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'include_prices': NotRequired[bool],
}, total=False)

DefillamaDexSummaryResponse = ModelDefillamaDefiLlamaResponseDoc
DefillamaDexSummaryParams = TypedDict('DefillamaDexSummaryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

DefillamaFeeSummaryResponse = ModelDefillamaDefiLlamaResponseDoc
DefillamaFeeSummaryParams = TypedDict('DefillamaFeeSummaryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'data_type': NotRequired[Literal['dailyFees', 'dailyRevenue', 'dailyHoldersRevenue', 'dailyProtocolRevenue', 'dailyUserFees', 'dailySupplySideRevenue', 'dailyBribesRevenue', 'dailyTokenTaxes', 'dailyAppFees', 'dailyAppRevenue']],
}, total=False)

DefillamaOptionsSummaryResponse = ModelDefillamaDefiLlamaResponseDoc
DefillamaOptionsSummaryParams = TypedDict('DefillamaOptionsSummaryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
    'data_type': NotRequired[Literal['dailyNotionalVolume', 'dailyPremiumVolume']],
}, total=False)

DefillamaTvlResponse = ModelDefillamaDefiLlamaResponseDoc
DefillamaTvlParams = TypedDict('DefillamaTvlParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

DefillamaPoolChartResponse = ModelDefillamaDefiLlamaResponseDoc
DefillamaPoolChartParams = TypedDict('DefillamaPoolChartParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'pool_id': Required[str],
}, total=False)

class DefillamaGroup:
    @overload
    def categories(self, **params: Unpack[DefillamaCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[DefillamaCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[DefillamaCategoriesDefaultParams]) -> DefillamaCategoriesResponse: ...
    @overload
    def chains(self, **params: Unpack[DefillamaChainsStreamParams]) -> BinaryIO: ...
    @overload
    def chains(self, **params: Unpack[DefillamaChainsTextResponseParams]) -> str: ...
    @overload
    def chains(self, **params: Unpack[DefillamaChainsDefaultParams]) -> DefillamaChainsResponse: ...
    @overload
    def chain_tvl_history(self, **params: Unpack[DefillamaChainTvlHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def chain_tvl_history(self, **params: Unpack[DefillamaChainTvlHistoryTextResponseParams]) -> str: ...
    @overload
    def chain_tvl_history(self, **params: Unpack[DefillamaChainTvlHistoryDefaultParams]) -> DefillamaChainTvlHistoryResponse: ...
    @overload
    def chain_history(self, **params: Unpack[DefillamaChainHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def chain_history(self, **params: Unpack[DefillamaChainHistoryTextResponseParams]) -> str: ...
    @overload
    def chain_history(self, **params: Unpack[DefillamaChainHistoryDefaultParams]) -> DefillamaChainHistoryResponse: ...
    @overload
    def block(self, **params: Unpack[DefillamaBlockStreamParams]) -> BinaryIO: ...
    @overload
    def block(self, **params: Unpack[DefillamaBlockTextResponseParams]) -> str: ...
    @overload
    def block(self, **params: Unpack[DefillamaBlockDefaultParams]) -> DefillamaBlockResponse: ...
    @overload
    def coin_chart(self, **params: Unpack[DefillamaCoinChartStreamParams]) -> BinaryIO: ...
    @overload
    def coin_chart(self, **params: Unpack[DefillamaCoinChartTextResponseParams]) -> str: ...
    @overload
    def coin_chart(self, **params: Unpack[DefillamaCoinChartDefaultParams]) -> DefillamaCoinChartResponse: ...
    @overload
    def coin_percentage(self, **params: Unpack[DefillamaCoinPercentageStreamParams]) -> BinaryIO: ...
    @overload
    def coin_percentage(self, **params: Unpack[DefillamaCoinPercentageTextResponseParams]) -> str: ...
    @overload
    def coin_percentage(self, **params: Unpack[DefillamaCoinPercentageDefaultParams]) -> DefillamaCoinPercentageResponse: ...
    @overload
    def coin_prices(self, **params: Unpack[DefillamaCoinPricesStreamParams]) -> BinaryIO: ...
    @overload
    def coin_prices(self, **params: Unpack[DefillamaCoinPricesTextResponseParams]) -> str: ...
    @overload
    def coin_prices(self, **params: Unpack[DefillamaCoinPricesDefaultParams]) -> DefillamaCoinPricesResponse: ...
    @overload
    def coin_prices_batch_history(self, **params: Unpack[DefillamaCoinPricesBatchHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def coin_prices_batch_history(self, **params: Unpack[DefillamaCoinPricesBatchHistoryTextResponseParams]) -> str: ...
    @overload
    def coin_prices_batch_history(self, **params: Unpack[DefillamaCoinPricesBatchHistoryDefaultParams]) -> DefillamaCoinPricesBatchHistoryResponse: ...
    @overload
    def coin_prices_first(self, **params: Unpack[DefillamaCoinPricesFirstStreamParams]) -> BinaryIO: ...
    @overload
    def coin_prices_first(self, **params: Unpack[DefillamaCoinPricesFirstTextResponseParams]) -> str: ...
    @overload
    def coin_prices_first(self, **params: Unpack[DefillamaCoinPricesFirstDefaultParams]) -> DefillamaCoinPricesFirstResponse: ...
    @overload
    def coin_prices_historical(self, **params: Unpack[DefillamaCoinPricesHistoricalStreamParams]) -> BinaryIO: ...
    @overload
    def coin_prices_historical(self, **params: Unpack[DefillamaCoinPricesHistoricalTextResponseParams]) -> str: ...
    @overload
    def coin_prices_historical(self, **params: Unpack[DefillamaCoinPricesHistoricalDefaultParams]) -> DefillamaCoinPricesHistoricalResponse: ...
    @overload
    def dexs(self, **params: Unpack[DefillamaDexsStreamParams]) -> BinaryIO: ...
    @overload
    def dexs(self, **params: Unpack[DefillamaDexsTextResponseParams]) -> str: ...
    @overload
    def dexs(self, **params: Unpack[DefillamaDexsDefaultParams]) -> DefillamaDexsResponse: ...
    @overload
    def fees(self, **params: Unpack[DefillamaFeesStreamParams]) -> BinaryIO: ...
    @overload
    def fees(self, **params: Unpack[DefillamaFeesTextResponseParams]) -> str: ...
    @overload
    def fees(self, **params: Unpack[DefillamaFeesDefaultParams]) -> DefillamaFeesResponse: ...
    @overload
    def open_interest(self, **params: Unpack[DefillamaOpenInterestStreamParams]) -> BinaryIO: ...
    @overload
    def open_interest(self, **params: Unpack[DefillamaOpenInterestTextResponseParams]) -> str: ...
    @overload
    def open_interest(self, **params: Unpack[DefillamaOpenInterestDefaultParams]) -> DefillamaOpenInterestResponse: ...
    @overload
    def options(self, **params: Unpack[DefillamaOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def options(self, **params: Unpack[DefillamaOptionsTextResponseParams]) -> str: ...
    @overload
    def options(self, **params: Unpack[DefillamaOptionsDefaultParams]) -> DefillamaOptionsResponse: ...
    @overload
    def protocol(self, **params: Unpack[DefillamaProtocolStreamParams]) -> BinaryIO: ...
    @overload
    def protocol(self, **params: Unpack[DefillamaProtocolTextResponseParams]) -> str: ...
    @overload
    def protocol(self, **params: Unpack[DefillamaProtocolDefaultParams]) -> DefillamaProtocolResponse: ...
    @overload
    def protocols(self, **params: Unpack[DefillamaProtocolsStreamParams]) -> BinaryIO: ...
    @overload
    def protocols(self, **params: Unpack[DefillamaProtocolsTextResponseParams]) -> str: ...
    @overload
    def protocols(self, **params: Unpack[DefillamaProtocolsDefaultParams]) -> DefillamaProtocolsResponse: ...
    @overload
    def stablecoin_chains(self, **params: Unpack[DefillamaStablecoinChainsStreamParams]) -> BinaryIO: ...
    @overload
    def stablecoin_chains(self, **params: Unpack[DefillamaStablecoinChainsTextResponseParams]) -> str: ...
    @overload
    def stablecoin_chains(self, **params: Unpack[DefillamaStablecoinChainsDefaultParams]) -> DefillamaStablecoinChainsResponse: ...
    @overload
    def stablecoin_charts(self, **params: Unpack[DefillamaStablecoinChartsStreamParams]) -> BinaryIO: ...
    @overload
    def stablecoin_charts(self, **params: Unpack[DefillamaStablecoinChartsTextResponseParams]) -> str: ...
    @overload
    def stablecoin_charts(self, **params: Unpack[DefillamaStablecoinChartsDefaultParams]) -> DefillamaStablecoinChartsResponse: ...
    @overload
    def stablecoin_prices(self, **params: Unpack[DefillamaStablecoinPricesStreamParams]) -> BinaryIO: ...
    @overload
    def stablecoin_prices(self, **params: Unpack[DefillamaStablecoinPricesTextResponseParams]) -> str: ...
    @overload
    def stablecoin_prices(self, **params: Unpack[DefillamaStablecoinPricesDefaultParams]) -> DefillamaStablecoinPricesResponse: ...
    @overload
    def stablecoin(self, **params: Unpack[DefillamaStablecoinStreamParams]) -> BinaryIO: ...
    @overload
    def stablecoin(self, **params: Unpack[DefillamaStablecoinTextResponseParams]) -> str: ...
    @overload
    def stablecoin(self, **params: Unpack[DefillamaStablecoinDefaultParams]) -> DefillamaStablecoinResponse: ...
    @overload
    def stablecoins(self, **params: Unpack[DefillamaStablecoinsStreamParams]) -> BinaryIO: ...
    @overload
    def stablecoins(self, **params: Unpack[DefillamaStablecoinsTextResponseParams]) -> str: ...
    @overload
    def stablecoins(self, **params: Unpack[DefillamaStablecoinsDefaultParams]) -> DefillamaStablecoinsResponse: ...
    @overload
    def dex_summary(self, **params: Unpack[DefillamaDexSummaryStreamParams]) -> BinaryIO: ...
    @overload
    def dex_summary(self, **params: Unpack[DefillamaDexSummaryTextResponseParams]) -> str: ...
    @overload
    def dex_summary(self, **params: Unpack[DefillamaDexSummaryDefaultParams]) -> DefillamaDexSummaryResponse: ...
    @overload
    def fee_summary(self, **params: Unpack[DefillamaFeeSummaryStreamParams]) -> BinaryIO: ...
    @overload
    def fee_summary(self, **params: Unpack[DefillamaFeeSummaryTextResponseParams]) -> str: ...
    @overload
    def fee_summary(self, **params: Unpack[DefillamaFeeSummaryDefaultParams]) -> DefillamaFeeSummaryResponse: ...
    @overload
    def options_summary(self, **params: Unpack[DefillamaOptionsSummaryStreamParams]) -> BinaryIO: ...
    @overload
    def options_summary(self, **params: Unpack[DefillamaOptionsSummaryTextResponseParams]) -> str: ...
    @overload
    def options_summary(self, **params: Unpack[DefillamaOptionsSummaryDefaultParams]) -> DefillamaOptionsSummaryResponse: ...
    @overload
    def tvl(self, **params: Unpack[DefillamaTvlStreamParams]) -> BinaryIO: ...
    @overload
    def tvl(self, **params: Unpack[DefillamaTvlTextResponseParams]) -> str: ...
    @overload
    def tvl(self, **params: Unpack[DefillamaTvlDefaultParams]) -> DefillamaTvlResponse: ...
    @overload
    def pool_chart(self, **params: Unpack[DefillamaPoolChartStreamParams]) -> BinaryIO: ...
    @overload
    def pool_chart(self, **params: Unpack[DefillamaPoolChartTextResponseParams]) -> str: ...
    @overload
    def pool_chart(self, **params: Unpack[DefillamaPoolChartDefaultParams]) -> DefillamaPoolChartResponse: ...

OperationId = Literal[
    'defillama-categories',
    'defillama-chains',
    'defillama-chain-tvl-history',
    'defillama-chain-history',
    'defillama-block',
    'defillama-coin-chart',
    'defillama-coin-percentage',
    'defillama-coin-prices',
    'defillama-coin-prices-batch-history',
    'defillama-coin-prices-first',
    'defillama-coin-prices-historical',
    'defillama-dexs',
    'defillama-fees',
    'defillama-open-interest',
    'defillama-options',
    'defillama-protocol',
    'defillama-protocols',
    'defillama-stablecoin-chains',
    'defillama-stablecoin-charts',
    'defillama-stablecoin-prices',
    'defillama-stablecoin',
    'defillama-stablecoins',
    'defillama-dex-summary',
    'defillama-fee-summary',
    'defillama-options-summary',
    'defillama-tvl',
    'defillama-pool-chart',
]

class CrawloraClient:
    defillama: DefillamaGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['defillama-categories'],
        params: DefillamaCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['defillama-chains'],
        params: DefillamaChainsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaChainsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['defillama-chain-tvl-history'],
        params: DefillamaChainTvlHistoryParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaChainTvlHistoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['defillama-chain-history'],
        params: DefillamaChainHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaChainHistoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['defillama-block'],
        params: DefillamaBlockParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaBlockResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['defillama-coin-chart'],
        params: DefillamaCoinChartParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaCoinChartResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['defillama-coin-percentage'],
        params: DefillamaCoinPercentageParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaCoinPercentageResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['defillama-coin-prices'],
        params: DefillamaCoinPricesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaCoinPricesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['defillama-coin-prices-batch-history'],
        params: DefillamaCoinPricesBatchHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaCoinPricesBatchHistoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['defillama-coin-prices-first'],
        params: DefillamaCoinPricesFirstParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaCoinPricesFirstResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['defillama-coin-prices-historical'],
        params: DefillamaCoinPricesHistoricalParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaCoinPricesHistoricalResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['defillama-dexs'],
        params: DefillamaDexsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaDexsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['defillama-fees'],
        params: DefillamaFeesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaFeesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['defillama-open-interest'],
        params: DefillamaOpenInterestParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaOpenInterestResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['defillama-options'],
        params: DefillamaOptionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaOptionsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['defillama-protocol'],
        params: DefillamaProtocolParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaProtocolResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['defillama-protocols'],
        params: DefillamaProtocolsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaProtocolsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['defillama-stablecoin-chains'],
        params: DefillamaStablecoinChainsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaStablecoinChainsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['defillama-stablecoin-charts'],
        params: DefillamaStablecoinChartsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaStablecoinChartsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['defillama-stablecoin-prices'],
        params: DefillamaStablecoinPricesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaStablecoinPricesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['defillama-stablecoin'],
        params: DefillamaStablecoinParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaStablecoinResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['defillama-stablecoins'],
        params: DefillamaStablecoinsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaStablecoinsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['defillama-dex-summary'],
        params: DefillamaDexSummaryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaDexSummaryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['defillama-fee-summary'],
        params: DefillamaFeeSummaryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaFeeSummaryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['defillama-options-summary'],
        params: DefillamaOptionsSummaryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaOptionsSummaryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['defillama-tvl'],
        params: DefillamaTvlParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaTvlResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['defillama-pool-chart'],
        params: DefillamaPoolChartParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaPoolChartResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['defillama-categories'],
        params: DefillamaCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['defillama-chains'],
        params: DefillamaChainsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaChainsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['defillama-chain-tvl-history'],
        params: DefillamaChainTvlHistoryParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaChainTvlHistoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['defillama-chain-history'],
        params: DefillamaChainHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaChainHistoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['defillama-block'],
        params: DefillamaBlockParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaBlockResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['defillama-coin-chart'],
        params: DefillamaCoinChartParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaCoinChartResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['defillama-coin-percentage'],
        params: DefillamaCoinPercentageParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaCoinPercentageResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['defillama-coin-prices'],
        params: DefillamaCoinPricesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaCoinPricesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['defillama-coin-prices-batch-history'],
        params: DefillamaCoinPricesBatchHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaCoinPricesBatchHistoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['defillama-coin-prices-first'],
        params: DefillamaCoinPricesFirstParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaCoinPricesFirstResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['defillama-coin-prices-historical'],
        params: DefillamaCoinPricesHistoricalParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaCoinPricesHistoricalResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['defillama-dexs'],
        params: DefillamaDexsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaDexsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['defillama-fees'],
        params: DefillamaFeesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaFeesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['defillama-open-interest'],
        params: DefillamaOpenInterestParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaOpenInterestResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['defillama-options'],
        params: DefillamaOptionsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaOptionsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['defillama-protocol'],
        params: DefillamaProtocolParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaProtocolResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['defillama-protocols'],
        params: DefillamaProtocolsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaProtocolsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['defillama-stablecoin-chains'],
        params: DefillamaStablecoinChainsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaStablecoinChainsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['defillama-stablecoin-charts'],
        params: DefillamaStablecoinChartsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaStablecoinChartsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['defillama-stablecoin-prices'],
        params: DefillamaStablecoinPricesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaStablecoinPricesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['defillama-stablecoin'],
        params: DefillamaStablecoinParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaStablecoinResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['defillama-stablecoins'],
        params: DefillamaStablecoinsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaStablecoinsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['defillama-dex-summary'],
        params: DefillamaDexSummaryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaDexSummaryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['defillama-fee-summary'],
        params: DefillamaFeeSummaryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaFeeSummaryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['defillama-options-summary'],
        params: DefillamaOptionsSummaryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaOptionsSummaryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['defillama-tvl'],
        params: DefillamaTvlParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaTvlResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['defillama-pool-chart'],
        params: DefillamaPoolChartParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DefillamaPoolChartResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class DefiLlamaClient(CrawloraClient):
    def __enter__(self) -> DefiLlamaClient: ...
    @overload
    def categories(self, **params: Unpack[DefillamaCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[DefillamaCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[DefillamaCategoriesDefaultParams]) -> DefillamaCategoriesResponse: ...
    @overload
    def chains(self, **params: Unpack[DefillamaChainsStreamParams]) -> BinaryIO: ...
    @overload
    def chains(self, **params: Unpack[DefillamaChainsTextResponseParams]) -> str: ...
    @overload
    def chains(self, **params: Unpack[DefillamaChainsDefaultParams]) -> DefillamaChainsResponse: ...
    @overload
    def chain_tvl_history(self, **params: Unpack[DefillamaChainTvlHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def chain_tvl_history(self, **params: Unpack[DefillamaChainTvlHistoryTextResponseParams]) -> str: ...
    @overload
    def chain_tvl_history(self, **params: Unpack[DefillamaChainTvlHistoryDefaultParams]) -> DefillamaChainTvlHistoryResponse: ...
    @overload
    def chain_history(self, **params: Unpack[DefillamaChainHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def chain_history(self, **params: Unpack[DefillamaChainHistoryTextResponseParams]) -> str: ...
    @overload
    def chain_history(self, **params: Unpack[DefillamaChainHistoryDefaultParams]) -> DefillamaChainHistoryResponse: ...
    @overload
    def block(self, **params: Unpack[DefillamaBlockStreamParams]) -> BinaryIO: ...
    @overload
    def block(self, **params: Unpack[DefillamaBlockTextResponseParams]) -> str: ...
    @overload
    def block(self, **params: Unpack[DefillamaBlockDefaultParams]) -> DefillamaBlockResponse: ...
    @overload
    def coin_chart(self, **params: Unpack[DefillamaCoinChartStreamParams]) -> BinaryIO: ...
    @overload
    def coin_chart(self, **params: Unpack[DefillamaCoinChartTextResponseParams]) -> str: ...
    @overload
    def coin_chart(self, **params: Unpack[DefillamaCoinChartDefaultParams]) -> DefillamaCoinChartResponse: ...
    @overload
    def coin_percentage(self, **params: Unpack[DefillamaCoinPercentageStreamParams]) -> BinaryIO: ...
    @overload
    def coin_percentage(self, **params: Unpack[DefillamaCoinPercentageTextResponseParams]) -> str: ...
    @overload
    def coin_percentage(self, **params: Unpack[DefillamaCoinPercentageDefaultParams]) -> DefillamaCoinPercentageResponse: ...
    @overload
    def coin_prices(self, **params: Unpack[DefillamaCoinPricesStreamParams]) -> BinaryIO: ...
    @overload
    def coin_prices(self, **params: Unpack[DefillamaCoinPricesTextResponseParams]) -> str: ...
    @overload
    def coin_prices(self, **params: Unpack[DefillamaCoinPricesDefaultParams]) -> DefillamaCoinPricesResponse: ...
    @overload
    def coin_prices_batch_history(self, **params: Unpack[DefillamaCoinPricesBatchHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def coin_prices_batch_history(self, **params: Unpack[DefillamaCoinPricesBatchHistoryTextResponseParams]) -> str: ...
    @overload
    def coin_prices_batch_history(self, **params: Unpack[DefillamaCoinPricesBatchHistoryDefaultParams]) -> DefillamaCoinPricesBatchHistoryResponse: ...
    @overload
    def coin_prices_first(self, **params: Unpack[DefillamaCoinPricesFirstStreamParams]) -> BinaryIO: ...
    @overload
    def coin_prices_first(self, **params: Unpack[DefillamaCoinPricesFirstTextResponseParams]) -> str: ...
    @overload
    def coin_prices_first(self, **params: Unpack[DefillamaCoinPricesFirstDefaultParams]) -> DefillamaCoinPricesFirstResponse: ...
    @overload
    def coin_prices_historical(self, **params: Unpack[DefillamaCoinPricesHistoricalStreamParams]) -> BinaryIO: ...
    @overload
    def coin_prices_historical(self, **params: Unpack[DefillamaCoinPricesHistoricalTextResponseParams]) -> str: ...
    @overload
    def coin_prices_historical(self, **params: Unpack[DefillamaCoinPricesHistoricalDefaultParams]) -> DefillamaCoinPricesHistoricalResponse: ...
    @overload
    def dexs(self, **params: Unpack[DefillamaDexsStreamParams]) -> BinaryIO: ...
    @overload
    def dexs(self, **params: Unpack[DefillamaDexsTextResponseParams]) -> str: ...
    @overload
    def dexs(self, **params: Unpack[DefillamaDexsDefaultParams]) -> DefillamaDexsResponse: ...
    @overload
    def fees(self, **params: Unpack[DefillamaFeesStreamParams]) -> BinaryIO: ...
    @overload
    def fees(self, **params: Unpack[DefillamaFeesTextResponseParams]) -> str: ...
    @overload
    def fees(self, **params: Unpack[DefillamaFeesDefaultParams]) -> DefillamaFeesResponse: ...
    @overload
    def open_interest(self, **params: Unpack[DefillamaOpenInterestStreamParams]) -> BinaryIO: ...
    @overload
    def open_interest(self, **params: Unpack[DefillamaOpenInterestTextResponseParams]) -> str: ...
    @overload
    def open_interest(self, **params: Unpack[DefillamaOpenInterestDefaultParams]) -> DefillamaOpenInterestResponse: ...
    @overload
    def options(self, **params: Unpack[DefillamaOptionsStreamParams]) -> BinaryIO: ...
    @overload
    def options(self, **params: Unpack[DefillamaOptionsTextResponseParams]) -> str: ...
    @overload
    def options(self, **params: Unpack[DefillamaOptionsDefaultParams]) -> DefillamaOptionsResponse: ...
    @overload
    def protocol(self, **params: Unpack[DefillamaProtocolStreamParams]) -> BinaryIO: ...
    @overload
    def protocol(self, **params: Unpack[DefillamaProtocolTextResponseParams]) -> str: ...
    @overload
    def protocol(self, **params: Unpack[DefillamaProtocolDefaultParams]) -> DefillamaProtocolResponse: ...
    @overload
    def protocols(self, **params: Unpack[DefillamaProtocolsStreamParams]) -> BinaryIO: ...
    @overload
    def protocols(self, **params: Unpack[DefillamaProtocolsTextResponseParams]) -> str: ...
    @overload
    def protocols(self, **params: Unpack[DefillamaProtocolsDefaultParams]) -> DefillamaProtocolsResponse: ...
    @overload
    def stablecoin_chains(self, **params: Unpack[DefillamaStablecoinChainsStreamParams]) -> BinaryIO: ...
    @overload
    def stablecoin_chains(self, **params: Unpack[DefillamaStablecoinChainsTextResponseParams]) -> str: ...
    @overload
    def stablecoin_chains(self, **params: Unpack[DefillamaStablecoinChainsDefaultParams]) -> DefillamaStablecoinChainsResponse: ...
    @overload
    def stablecoin_charts(self, **params: Unpack[DefillamaStablecoinChartsStreamParams]) -> BinaryIO: ...
    @overload
    def stablecoin_charts(self, **params: Unpack[DefillamaStablecoinChartsTextResponseParams]) -> str: ...
    @overload
    def stablecoin_charts(self, **params: Unpack[DefillamaStablecoinChartsDefaultParams]) -> DefillamaStablecoinChartsResponse: ...
    @overload
    def stablecoin_prices(self, **params: Unpack[DefillamaStablecoinPricesStreamParams]) -> BinaryIO: ...
    @overload
    def stablecoin_prices(self, **params: Unpack[DefillamaStablecoinPricesTextResponseParams]) -> str: ...
    @overload
    def stablecoin_prices(self, **params: Unpack[DefillamaStablecoinPricesDefaultParams]) -> DefillamaStablecoinPricesResponse: ...
    @overload
    def stablecoin(self, **params: Unpack[DefillamaStablecoinStreamParams]) -> BinaryIO: ...
    @overload
    def stablecoin(self, **params: Unpack[DefillamaStablecoinTextResponseParams]) -> str: ...
    @overload
    def stablecoin(self, **params: Unpack[DefillamaStablecoinDefaultParams]) -> DefillamaStablecoinResponse: ...
    @overload
    def stablecoins(self, **params: Unpack[DefillamaStablecoinsStreamParams]) -> BinaryIO: ...
    @overload
    def stablecoins(self, **params: Unpack[DefillamaStablecoinsTextResponseParams]) -> str: ...
    @overload
    def stablecoins(self, **params: Unpack[DefillamaStablecoinsDefaultParams]) -> DefillamaStablecoinsResponse: ...
    @overload
    def dex_summary(self, **params: Unpack[DefillamaDexSummaryStreamParams]) -> BinaryIO: ...
    @overload
    def dex_summary(self, **params: Unpack[DefillamaDexSummaryTextResponseParams]) -> str: ...
    @overload
    def dex_summary(self, **params: Unpack[DefillamaDexSummaryDefaultParams]) -> DefillamaDexSummaryResponse: ...
    @overload
    def fee_summary(self, **params: Unpack[DefillamaFeeSummaryStreamParams]) -> BinaryIO: ...
    @overload
    def fee_summary(self, **params: Unpack[DefillamaFeeSummaryTextResponseParams]) -> str: ...
    @overload
    def fee_summary(self, **params: Unpack[DefillamaFeeSummaryDefaultParams]) -> DefillamaFeeSummaryResponse: ...
    @overload
    def options_summary(self, **params: Unpack[DefillamaOptionsSummaryStreamParams]) -> BinaryIO: ...
    @overload
    def options_summary(self, **params: Unpack[DefillamaOptionsSummaryTextResponseParams]) -> str: ...
    @overload
    def options_summary(self, **params: Unpack[DefillamaOptionsSummaryDefaultParams]) -> DefillamaOptionsSummaryResponse: ...
    @overload
    def tvl(self, **params: Unpack[DefillamaTvlStreamParams]) -> BinaryIO: ...
    @overload
    def tvl(self, **params: Unpack[DefillamaTvlTextResponseParams]) -> str: ...
    @overload
    def tvl(self, **params: Unpack[DefillamaTvlDefaultParams]) -> DefillamaTvlResponse: ...
    @overload
    def pool_chart(self, **params: Unpack[DefillamaPoolChartStreamParams]) -> BinaryIO: ...
    @overload
    def pool_chart(self, **params: Unpack[DefillamaPoolChartTextResponseParams]) -> str: ...
    @overload
    def pool_chart(self, **params: Unpack[DefillamaPoolChartDefaultParams]) -> DefillamaPoolChartResponse: ...

class AsyncDefiLlamaClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncDefiLlamaClient: ...
    defillama: _AsyncDefillamaGroup
    @overload
    async def categories(self, **params: Unpack[DefillamaCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[DefillamaCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[DefillamaCategoriesDefaultParams]) -> DefillamaCategoriesResponse: ...
    @overload
    async def chains(self, **params: Unpack[DefillamaChainsStreamParams]) -> BinaryIO: ...
    @overload
    async def chains(self, **params: Unpack[DefillamaChainsTextResponseParams]) -> str: ...
    @overload
    async def chains(self, **params: Unpack[DefillamaChainsDefaultParams]) -> DefillamaChainsResponse: ...
    @overload
    async def chain_tvl_history(self, **params: Unpack[DefillamaChainTvlHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def chain_tvl_history(self, **params: Unpack[DefillamaChainTvlHistoryTextResponseParams]) -> str: ...
    @overload
    async def chain_tvl_history(self, **params: Unpack[DefillamaChainTvlHistoryDefaultParams]) -> DefillamaChainTvlHistoryResponse: ...
    @overload
    async def chain_history(self, **params: Unpack[DefillamaChainHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def chain_history(self, **params: Unpack[DefillamaChainHistoryTextResponseParams]) -> str: ...
    @overload
    async def chain_history(self, **params: Unpack[DefillamaChainHistoryDefaultParams]) -> DefillamaChainHistoryResponse: ...
    @overload
    async def block(self, **params: Unpack[DefillamaBlockStreamParams]) -> BinaryIO: ...
    @overload
    async def block(self, **params: Unpack[DefillamaBlockTextResponseParams]) -> str: ...
    @overload
    async def block(self, **params: Unpack[DefillamaBlockDefaultParams]) -> DefillamaBlockResponse: ...
    @overload
    async def coin_chart(self, **params: Unpack[DefillamaCoinChartStreamParams]) -> BinaryIO: ...
    @overload
    async def coin_chart(self, **params: Unpack[DefillamaCoinChartTextResponseParams]) -> str: ...
    @overload
    async def coin_chart(self, **params: Unpack[DefillamaCoinChartDefaultParams]) -> DefillamaCoinChartResponse: ...
    @overload
    async def coin_percentage(self, **params: Unpack[DefillamaCoinPercentageStreamParams]) -> BinaryIO: ...
    @overload
    async def coin_percentage(self, **params: Unpack[DefillamaCoinPercentageTextResponseParams]) -> str: ...
    @overload
    async def coin_percentage(self, **params: Unpack[DefillamaCoinPercentageDefaultParams]) -> DefillamaCoinPercentageResponse: ...
    @overload
    async def coin_prices(self, **params: Unpack[DefillamaCoinPricesStreamParams]) -> BinaryIO: ...
    @overload
    async def coin_prices(self, **params: Unpack[DefillamaCoinPricesTextResponseParams]) -> str: ...
    @overload
    async def coin_prices(self, **params: Unpack[DefillamaCoinPricesDefaultParams]) -> DefillamaCoinPricesResponse: ...
    @overload
    async def coin_prices_batch_history(self, **params: Unpack[DefillamaCoinPricesBatchHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def coin_prices_batch_history(self, **params: Unpack[DefillamaCoinPricesBatchHistoryTextResponseParams]) -> str: ...
    @overload
    async def coin_prices_batch_history(self, **params: Unpack[DefillamaCoinPricesBatchHistoryDefaultParams]) -> DefillamaCoinPricesBatchHistoryResponse: ...
    @overload
    async def coin_prices_first(self, **params: Unpack[DefillamaCoinPricesFirstStreamParams]) -> BinaryIO: ...
    @overload
    async def coin_prices_first(self, **params: Unpack[DefillamaCoinPricesFirstTextResponseParams]) -> str: ...
    @overload
    async def coin_prices_first(self, **params: Unpack[DefillamaCoinPricesFirstDefaultParams]) -> DefillamaCoinPricesFirstResponse: ...
    @overload
    async def coin_prices_historical(self, **params: Unpack[DefillamaCoinPricesHistoricalStreamParams]) -> BinaryIO: ...
    @overload
    async def coin_prices_historical(self, **params: Unpack[DefillamaCoinPricesHistoricalTextResponseParams]) -> str: ...
    @overload
    async def coin_prices_historical(self, **params: Unpack[DefillamaCoinPricesHistoricalDefaultParams]) -> DefillamaCoinPricesHistoricalResponse: ...
    @overload
    async def dexs(self, **params: Unpack[DefillamaDexsStreamParams]) -> BinaryIO: ...
    @overload
    async def dexs(self, **params: Unpack[DefillamaDexsTextResponseParams]) -> str: ...
    @overload
    async def dexs(self, **params: Unpack[DefillamaDexsDefaultParams]) -> DefillamaDexsResponse: ...
    @overload
    async def fees(self, **params: Unpack[DefillamaFeesStreamParams]) -> BinaryIO: ...
    @overload
    async def fees(self, **params: Unpack[DefillamaFeesTextResponseParams]) -> str: ...
    @overload
    async def fees(self, **params: Unpack[DefillamaFeesDefaultParams]) -> DefillamaFeesResponse: ...
    @overload
    async def open_interest(self, **params: Unpack[DefillamaOpenInterestStreamParams]) -> BinaryIO: ...
    @overload
    async def open_interest(self, **params: Unpack[DefillamaOpenInterestTextResponseParams]) -> str: ...
    @overload
    async def open_interest(self, **params: Unpack[DefillamaOpenInterestDefaultParams]) -> DefillamaOpenInterestResponse: ...
    @overload
    async def options(self, **params: Unpack[DefillamaOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def options(self, **params: Unpack[DefillamaOptionsTextResponseParams]) -> str: ...
    @overload
    async def options(self, **params: Unpack[DefillamaOptionsDefaultParams]) -> DefillamaOptionsResponse: ...
    @overload
    async def protocol(self, **params: Unpack[DefillamaProtocolStreamParams]) -> BinaryIO: ...
    @overload
    async def protocol(self, **params: Unpack[DefillamaProtocolTextResponseParams]) -> str: ...
    @overload
    async def protocol(self, **params: Unpack[DefillamaProtocolDefaultParams]) -> DefillamaProtocolResponse: ...
    @overload
    async def protocols(self, **params: Unpack[DefillamaProtocolsStreamParams]) -> BinaryIO: ...
    @overload
    async def protocols(self, **params: Unpack[DefillamaProtocolsTextResponseParams]) -> str: ...
    @overload
    async def protocols(self, **params: Unpack[DefillamaProtocolsDefaultParams]) -> DefillamaProtocolsResponse: ...
    @overload
    async def stablecoin_chains(self, **params: Unpack[DefillamaStablecoinChainsStreamParams]) -> BinaryIO: ...
    @overload
    async def stablecoin_chains(self, **params: Unpack[DefillamaStablecoinChainsTextResponseParams]) -> str: ...
    @overload
    async def stablecoin_chains(self, **params: Unpack[DefillamaStablecoinChainsDefaultParams]) -> DefillamaStablecoinChainsResponse: ...
    @overload
    async def stablecoin_charts(self, **params: Unpack[DefillamaStablecoinChartsStreamParams]) -> BinaryIO: ...
    @overload
    async def stablecoin_charts(self, **params: Unpack[DefillamaStablecoinChartsTextResponseParams]) -> str: ...
    @overload
    async def stablecoin_charts(self, **params: Unpack[DefillamaStablecoinChartsDefaultParams]) -> DefillamaStablecoinChartsResponse: ...
    @overload
    async def stablecoin_prices(self, **params: Unpack[DefillamaStablecoinPricesStreamParams]) -> BinaryIO: ...
    @overload
    async def stablecoin_prices(self, **params: Unpack[DefillamaStablecoinPricesTextResponseParams]) -> str: ...
    @overload
    async def stablecoin_prices(self, **params: Unpack[DefillamaStablecoinPricesDefaultParams]) -> DefillamaStablecoinPricesResponse: ...
    @overload
    async def stablecoin(self, **params: Unpack[DefillamaStablecoinStreamParams]) -> BinaryIO: ...
    @overload
    async def stablecoin(self, **params: Unpack[DefillamaStablecoinTextResponseParams]) -> str: ...
    @overload
    async def stablecoin(self, **params: Unpack[DefillamaStablecoinDefaultParams]) -> DefillamaStablecoinResponse: ...
    @overload
    async def stablecoins(self, **params: Unpack[DefillamaStablecoinsStreamParams]) -> BinaryIO: ...
    @overload
    async def stablecoins(self, **params: Unpack[DefillamaStablecoinsTextResponseParams]) -> str: ...
    @overload
    async def stablecoins(self, **params: Unpack[DefillamaStablecoinsDefaultParams]) -> DefillamaStablecoinsResponse: ...
    @overload
    async def dex_summary(self, **params: Unpack[DefillamaDexSummaryStreamParams]) -> BinaryIO: ...
    @overload
    async def dex_summary(self, **params: Unpack[DefillamaDexSummaryTextResponseParams]) -> str: ...
    @overload
    async def dex_summary(self, **params: Unpack[DefillamaDexSummaryDefaultParams]) -> DefillamaDexSummaryResponse: ...
    @overload
    async def fee_summary(self, **params: Unpack[DefillamaFeeSummaryStreamParams]) -> BinaryIO: ...
    @overload
    async def fee_summary(self, **params: Unpack[DefillamaFeeSummaryTextResponseParams]) -> str: ...
    @overload
    async def fee_summary(self, **params: Unpack[DefillamaFeeSummaryDefaultParams]) -> DefillamaFeeSummaryResponse: ...
    @overload
    async def options_summary(self, **params: Unpack[DefillamaOptionsSummaryStreamParams]) -> BinaryIO: ...
    @overload
    async def options_summary(self, **params: Unpack[DefillamaOptionsSummaryTextResponseParams]) -> str: ...
    @overload
    async def options_summary(self, **params: Unpack[DefillamaOptionsSummaryDefaultParams]) -> DefillamaOptionsSummaryResponse: ...
    @overload
    async def tvl(self, **params: Unpack[DefillamaTvlStreamParams]) -> BinaryIO: ...
    @overload
    async def tvl(self, **params: Unpack[DefillamaTvlTextResponseParams]) -> str: ...
    @overload
    async def tvl(self, **params: Unpack[DefillamaTvlDefaultParams]) -> DefillamaTvlResponse: ...
    @overload
    async def pool_chart(self, **params: Unpack[DefillamaPoolChartStreamParams]) -> BinaryIO: ...
    @overload
    async def pool_chart(self, **params: Unpack[DefillamaPoolChartTextResponseParams]) -> str: ...
    @overload
    async def pool_chart(self, **params: Unpack[DefillamaPoolChartDefaultParams]) -> DefillamaPoolChartResponse: ...

class _AsyncDefillamaGroup:
    @overload
    async def categories(self, **params: Unpack[DefillamaCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[DefillamaCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[DefillamaCategoriesDefaultParams]) -> DefillamaCategoriesResponse: ...
    @overload
    async def chains(self, **params: Unpack[DefillamaChainsStreamParams]) -> BinaryIO: ...
    @overload
    async def chains(self, **params: Unpack[DefillamaChainsTextResponseParams]) -> str: ...
    @overload
    async def chains(self, **params: Unpack[DefillamaChainsDefaultParams]) -> DefillamaChainsResponse: ...
    @overload
    async def chain_tvl_history(self, **params: Unpack[DefillamaChainTvlHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def chain_tvl_history(self, **params: Unpack[DefillamaChainTvlHistoryTextResponseParams]) -> str: ...
    @overload
    async def chain_tvl_history(self, **params: Unpack[DefillamaChainTvlHistoryDefaultParams]) -> DefillamaChainTvlHistoryResponse: ...
    @overload
    async def chain_history(self, **params: Unpack[DefillamaChainHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def chain_history(self, **params: Unpack[DefillamaChainHistoryTextResponseParams]) -> str: ...
    @overload
    async def chain_history(self, **params: Unpack[DefillamaChainHistoryDefaultParams]) -> DefillamaChainHistoryResponse: ...
    @overload
    async def block(self, **params: Unpack[DefillamaBlockStreamParams]) -> BinaryIO: ...
    @overload
    async def block(self, **params: Unpack[DefillamaBlockTextResponseParams]) -> str: ...
    @overload
    async def block(self, **params: Unpack[DefillamaBlockDefaultParams]) -> DefillamaBlockResponse: ...
    @overload
    async def coin_chart(self, **params: Unpack[DefillamaCoinChartStreamParams]) -> BinaryIO: ...
    @overload
    async def coin_chart(self, **params: Unpack[DefillamaCoinChartTextResponseParams]) -> str: ...
    @overload
    async def coin_chart(self, **params: Unpack[DefillamaCoinChartDefaultParams]) -> DefillamaCoinChartResponse: ...
    @overload
    async def coin_percentage(self, **params: Unpack[DefillamaCoinPercentageStreamParams]) -> BinaryIO: ...
    @overload
    async def coin_percentage(self, **params: Unpack[DefillamaCoinPercentageTextResponseParams]) -> str: ...
    @overload
    async def coin_percentage(self, **params: Unpack[DefillamaCoinPercentageDefaultParams]) -> DefillamaCoinPercentageResponse: ...
    @overload
    async def coin_prices(self, **params: Unpack[DefillamaCoinPricesStreamParams]) -> BinaryIO: ...
    @overload
    async def coin_prices(self, **params: Unpack[DefillamaCoinPricesTextResponseParams]) -> str: ...
    @overload
    async def coin_prices(self, **params: Unpack[DefillamaCoinPricesDefaultParams]) -> DefillamaCoinPricesResponse: ...
    @overload
    async def coin_prices_batch_history(self, **params: Unpack[DefillamaCoinPricesBatchHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def coin_prices_batch_history(self, **params: Unpack[DefillamaCoinPricesBatchHistoryTextResponseParams]) -> str: ...
    @overload
    async def coin_prices_batch_history(self, **params: Unpack[DefillamaCoinPricesBatchHistoryDefaultParams]) -> DefillamaCoinPricesBatchHistoryResponse: ...
    @overload
    async def coin_prices_first(self, **params: Unpack[DefillamaCoinPricesFirstStreamParams]) -> BinaryIO: ...
    @overload
    async def coin_prices_first(self, **params: Unpack[DefillamaCoinPricesFirstTextResponseParams]) -> str: ...
    @overload
    async def coin_prices_first(self, **params: Unpack[DefillamaCoinPricesFirstDefaultParams]) -> DefillamaCoinPricesFirstResponse: ...
    @overload
    async def coin_prices_historical(self, **params: Unpack[DefillamaCoinPricesHistoricalStreamParams]) -> BinaryIO: ...
    @overload
    async def coin_prices_historical(self, **params: Unpack[DefillamaCoinPricesHistoricalTextResponseParams]) -> str: ...
    @overload
    async def coin_prices_historical(self, **params: Unpack[DefillamaCoinPricesHistoricalDefaultParams]) -> DefillamaCoinPricesHistoricalResponse: ...
    @overload
    async def dexs(self, **params: Unpack[DefillamaDexsStreamParams]) -> BinaryIO: ...
    @overload
    async def dexs(self, **params: Unpack[DefillamaDexsTextResponseParams]) -> str: ...
    @overload
    async def dexs(self, **params: Unpack[DefillamaDexsDefaultParams]) -> DefillamaDexsResponse: ...
    @overload
    async def fees(self, **params: Unpack[DefillamaFeesStreamParams]) -> BinaryIO: ...
    @overload
    async def fees(self, **params: Unpack[DefillamaFeesTextResponseParams]) -> str: ...
    @overload
    async def fees(self, **params: Unpack[DefillamaFeesDefaultParams]) -> DefillamaFeesResponse: ...
    @overload
    async def open_interest(self, **params: Unpack[DefillamaOpenInterestStreamParams]) -> BinaryIO: ...
    @overload
    async def open_interest(self, **params: Unpack[DefillamaOpenInterestTextResponseParams]) -> str: ...
    @overload
    async def open_interest(self, **params: Unpack[DefillamaOpenInterestDefaultParams]) -> DefillamaOpenInterestResponse: ...
    @overload
    async def options(self, **params: Unpack[DefillamaOptionsStreamParams]) -> BinaryIO: ...
    @overload
    async def options(self, **params: Unpack[DefillamaOptionsTextResponseParams]) -> str: ...
    @overload
    async def options(self, **params: Unpack[DefillamaOptionsDefaultParams]) -> DefillamaOptionsResponse: ...
    @overload
    async def protocol(self, **params: Unpack[DefillamaProtocolStreamParams]) -> BinaryIO: ...
    @overload
    async def protocol(self, **params: Unpack[DefillamaProtocolTextResponseParams]) -> str: ...
    @overload
    async def protocol(self, **params: Unpack[DefillamaProtocolDefaultParams]) -> DefillamaProtocolResponse: ...
    @overload
    async def protocols(self, **params: Unpack[DefillamaProtocolsStreamParams]) -> BinaryIO: ...
    @overload
    async def protocols(self, **params: Unpack[DefillamaProtocolsTextResponseParams]) -> str: ...
    @overload
    async def protocols(self, **params: Unpack[DefillamaProtocolsDefaultParams]) -> DefillamaProtocolsResponse: ...
    @overload
    async def stablecoin_chains(self, **params: Unpack[DefillamaStablecoinChainsStreamParams]) -> BinaryIO: ...
    @overload
    async def stablecoin_chains(self, **params: Unpack[DefillamaStablecoinChainsTextResponseParams]) -> str: ...
    @overload
    async def stablecoin_chains(self, **params: Unpack[DefillamaStablecoinChainsDefaultParams]) -> DefillamaStablecoinChainsResponse: ...
    @overload
    async def stablecoin_charts(self, **params: Unpack[DefillamaStablecoinChartsStreamParams]) -> BinaryIO: ...
    @overload
    async def stablecoin_charts(self, **params: Unpack[DefillamaStablecoinChartsTextResponseParams]) -> str: ...
    @overload
    async def stablecoin_charts(self, **params: Unpack[DefillamaStablecoinChartsDefaultParams]) -> DefillamaStablecoinChartsResponse: ...
    @overload
    async def stablecoin_prices(self, **params: Unpack[DefillamaStablecoinPricesStreamParams]) -> BinaryIO: ...
    @overload
    async def stablecoin_prices(self, **params: Unpack[DefillamaStablecoinPricesTextResponseParams]) -> str: ...
    @overload
    async def stablecoin_prices(self, **params: Unpack[DefillamaStablecoinPricesDefaultParams]) -> DefillamaStablecoinPricesResponse: ...
    @overload
    async def stablecoin(self, **params: Unpack[DefillamaStablecoinStreamParams]) -> BinaryIO: ...
    @overload
    async def stablecoin(self, **params: Unpack[DefillamaStablecoinTextResponseParams]) -> str: ...
    @overload
    async def stablecoin(self, **params: Unpack[DefillamaStablecoinDefaultParams]) -> DefillamaStablecoinResponse: ...
    @overload
    async def stablecoins(self, **params: Unpack[DefillamaStablecoinsStreamParams]) -> BinaryIO: ...
    @overload
    async def stablecoins(self, **params: Unpack[DefillamaStablecoinsTextResponseParams]) -> str: ...
    @overload
    async def stablecoins(self, **params: Unpack[DefillamaStablecoinsDefaultParams]) -> DefillamaStablecoinsResponse: ...
    @overload
    async def dex_summary(self, **params: Unpack[DefillamaDexSummaryStreamParams]) -> BinaryIO: ...
    @overload
    async def dex_summary(self, **params: Unpack[DefillamaDexSummaryTextResponseParams]) -> str: ...
    @overload
    async def dex_summary(self, **params: Unpack[DefillamaDexSummaryDefaultParams]) -> DefillamaDexSummaryResponse: ...
    @overload
    async def fee_summary(self, **params: Unpack[DefillamaFeeSummaryStreamParams]) -> BinaryIO: ...
    @overload
    async def fee_summary(self, **params: Unpack[DefillamaFeeSummaryTextResponseParams]) -> str: ...
    @overload
    async def fee_summary(self, **params: Unpack[DefillamaFeeSummaryDefaultParams]) -> DefillamaFeeSummaryResponse: ...
    @overload
    async def options_summary(self, **params: Unpack[DefillamaOptionsSummaryStreamParams]) -> BinaryIO: ...
    @overload
    async def options_summary(self, **params: Unpack[DefillamaOptionsSummaryTextResponseParams]) -> str: ...
    @overload
    async def options_summary(self, **params: Unpack[DefillamaOptionsSummaryDefaultParams]) -> DefillamaOptionsSummaryResponse: ...
    @overload
    async def tvl(self, **params: Unpack[DefillamaTvlStreamParams]) -> BinaryIO: ...
    @overload
    async def tvl(self, **params: Unpack[DefillamaTvlTextResponseParams]) -> str: ...
    @overload
    async def tvl(self, **params: Unpack[DefillamaTvlDefaultParams]) -> DefillamaTvlResponse: ...
    @overload
    async def pool_chart(self, **params: Unpack[DefillamaPoolChartStreamParams]) -> BinaryIO: ...
    @overload
    async def pool_chart(self, **params: Unpack[DefillamaPoolChartTextResponseParams]) -> str: ...
    @overload
    async def pool_chart(self, **params: Unpack[DefillamaPoolChartDefaultParams]) -> DefillamaPoolChartResponse: ...

DefillamaCategoriesDefaultParams = TypedDict('DefillamaCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DefillamaCategoriesTextResponseParams = TypedDict('DefillamaCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DefillamaCategoriesStreamParams = TypedDict('DefillamaCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DefillamaChainsDefaultParams = TypedDict('DefillamaChainsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DefillamaChainsTextResponseParams = TypedDict('DefillamaChainsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DefillamaChainsStreamParams = TypedDict('DefillamaChainsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DefillamaChainTvlHistoryDefaultParams = TypedDict('DefillamaChainTvlHistoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DefillamaChainTvlHistoryTextResponseParams = TypedDict('DefillamaChainTvlHistoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DefillamaChainTvlHistoryStreamParams = TypedDict('DefillamaChainTvlHistoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DefillamaChainHistoryDefaultParams = TypedDict('DefillamaChainHistoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'chain': Required[str],
}, total=False)

DefillamaChainHistoryTextResponseParams = TypedDict('DefillamaChainHistoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'chain': Required[str],
}, total=False)

DefillamaChainHistoryStreamParams = TypedDict('DefillamaChainHistoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'chain': Required[str],
}, total=False)

DefillamaBlockDefaultParams = TypedDict('DefillamaBlockDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'chain': Required[str],
    'timestamp': Required[int],
}, total=False)

DefillamaBlockTextResponseParams = TypedDict('DefillamaBlockTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'chain': Required[str],
    'timestamp': Required[int],
}, total=False)

DefillamaBlockStreamParams = TypedDict('DefillamaBlockStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'chain': Required[str],
    'timestamp': Required[int],
}, total=False)

DefillamaCoinChartDefaultParams = TypedDict('DefillamaCoinChartDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'coins': Required[str],
    'start': NotRequired[int],
    'end': NotRequired[int],
    'span': NotRequired[int],
    'period': NotRequired[Literal['1m', '5m', '15m', '30m', '1h', '2h', '4h', '6h', '12h', '1d', '2d', '3d', '1w', '2w', '3w', '1M', '2M', '3M', '6M', '12M']],
}, total=False)

DefillamaCoinChartTextResponseParams = TypedDict('DefillamaCoinChartTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'coins': Required[str],
    'start': NotRequired[int],
    'end': NotRequired[int],
    'span': NotRequired[int],
    'period': NotRequired[Literal['1m', '5m', '15m', '30m', '1h', '2h', '4h', '6h', '12h', '1d', '2d', '3d', '1w', '2w', '3w', '1M', '2M', '3M', '6M', '12M']],
}, total=False)

DefillamaCoinChartStreamParams = TypedDict('DefillamaCoinChartStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'coins': Required[str],
    'start': NotRequired[int],
    'end': NotRequired[int],
    'span': NotRequired[int],
    'period': NotRequired[Literal['1m', '5m', '15m', '30m', '1h', '2h', '4h', '6h', '12h', '1d', '2d', '3d', '1w', '2w', '3w', '1M', '2M', '3M', '6M', '12M']],
}, total=False)

DefillamaCoinPercentageDefaultParams = TypedDict('DefillamaCoinPercentageDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'coins': Required[str],
    'timestamp': NotRequired[int],
    'look_forward': NotRequired[bool],
    'period': NotRequired[Literal['5m', '15m', '30m', '1h', '2h', '4h', '6h', '12h', '1d', '2d', '3d', '1w', '2w', '3w', '2M', '3M', '6M', '12M']],
}, total=False)

DefillamaCoinPercentageTextResponseParams = TypedDict('DefillamaCoinPercentageTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'coins': Required[str],
    'timestamp': NotRequired[int],
    'look_forward': NotRequired[bool],
    'period': NotRequired[Literal['5m', '15m', '30m', '1h', '2h', '4h', '6h', '12h', '1d', '2d', '3d', '1w', '2w', '3w', '2M', '3M', '6M', '12M']],
}, total=False)

DefillamaCoinPercentageStreamParams = TypedDict('DefillamaCoinPercentageStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'coins': Required[str],
    'timestamp': NotRequired[int],
    'look_forward': NotRequired[bool],
    'period': NotRequired[Literal['5m', '15m', '30m', '1h', '2h', '4h', '6h', '12h', '1d', '2d', '3d', '1w', '2w', '3w', '2M', '3M', '6M', '12M']],
}, total=False)

DefillamaCoinPricesDefaultParams = TypedDict('DefillamaCoinPricesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'coins': Required[str],
}, total=False)

DefillamaCoinPricesTextResponseParams = TypedDict('DefillamaCoinPricesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'coins': Required[str],
}, total=False)

DefillamaCoinPricesStreamParams = TypedDict('DefillamaCoinPricesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'coins': Required[str],
}, total=False)

DefillamaCoinPricesBatchHistoryDefaultParams = TypedDict('DefillamaCoinPricesBatchHistoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'coins': Required[str],
}, total=False)

DefillamaCoinPricesBatchHistoryTextResponseParams = TypedDict('DefillamaCoinPricesBatchHistoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'coins': Required[str],
}, total=False)

DefillamaCoinPricesBatchHistoryStreamParams = TypedDict('DefillamaCoinPricesBatchHistoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'coins': Required[str],
}, total=False)

DefillamaCoinPricesFirstDefaultParams = TypedDict('DefillamaCoinPricesFirstDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'coins': Required[str],
}, total=False)

DefillamaCoinPricesFirstTextResponseParams = TypedDict('DefillamaCoinPricesFirstTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'coins': Required[str],
}, total=False)

DefillamaCoinPricesFirstStreamParams = TypedDict('DefillamaCoinPricesFirstStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'coins': Required[str],
}, total=False)

DefillamaCoinPricesHistoricalDefaultParams = TypedDict('DefillamaCoinPricesHistoricalDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'coins': Required[str],
    'timestamp': Required[int],
}, total=False)

DefillamaCoinPricesHistoricalTextResponseParams = TypedDict('DefillamaCoinPricesHistoricalTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'coins': Required[str],
    'timestamp': Required[int],
}, total=False)

DefillamaCoinPricesHistoricalStreamParams = TypedDict('DefillamaCoinPricesHistoricalStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'coins': Required[str],
    'timestamp': Required[int],
}, total=False)

DefillamaDexsDefaultParams = TypedDict('DefillamaDexsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'chain': NotRequired[str],
}, total=False)

DefillamaDexsTextResponseParams = TypedDict('DefillamaDexsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'chain': NotRequired[str],
}, total=False)

DefillamaDexsStreamParams = TypedDict('DefillamaDexsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'chain': NotRequired[str],
}, total=False)

DefillamaFeesDefaultParams = TypedDict('DefillamaFeesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'chain': NotRequired[str],
    'data_type': NotRequired[Literal['dailyFees', 'dailyRevenue', 'dailyHoldersRevenue', 'dailyProtocolRevenue', 'dailyUserFees', 'dailySupplySideRevenue', 'dailyBribesRevenue', 'dailyTokenTaxes', 'dailyAppFees', 'dailyAppRevenue']],
}, total=False)

DefillamaFeesTextResponseParams = TypedDict('DefillamaFeesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'chain': NotRequired[str],
    'data_type': NotRequired[Literal['dailyFees', 'dailyRevenue', 'dailyHoldersRevenue', 'dailyProtocolRevenue', 'dailyUserFees', 'dailySupplySideRevenue', 'dailyBribesRevenue', 'dailyTokenTaxes', 'dailyAppFees', 'dailyAppRevenue']],
}, total=False)

DefillamaFeesStreamParams = TypedDict('DefillamaFeesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'chain': NotRequired[str],
    'data_type': NotRequired[Literal['dailyFees', 'dailyRevenue', 'dailyHoldersRevenue', 'dailyProtocolRevenue', 'dailyUserFees', 'dailySupplySideRevenue', 'dailyBribesRevenue', 'dailyTokenTaxes', 'dailyAppFees', 'dailyAppRevenue']],
}, total=False)

DefillamaOpenInterestDefaultParams = TypedDict('DefillamaOpenInterestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'chain': NotRequired[str],
}, total=False)

DefillamaOpenInterestTextResponseParams = TypedDict('DefillamaOpenInterestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'chain': NotRequired[str],
}, total=False)

DefillamaOpenInterestStreamParams = TypedDict('DefillamaOpenInterestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'chain': NotRequired[str],
}, total=False)

DefillamaOptionsDefaultParams = TypedDict('DefillamaOptionsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'chain': NotRequired[str],
    'data_type': NotRequired[Literal['dailyNotionalVolume', 'dailyPremiumVolume']],
}, total=False)

DefillamaOptionsTextResponseParams = TypedDict('DefillamaOptionsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'chain': NotRequired[str],
    'data_type': NotRequired[Literal['dailyNotionalVolume', 'dailyPremiumVolume']],
}, total=False)

DefillamaOptionsStreamParams = TypedDict('DefillamaOptionsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'chain': NotRequired[str],
    'data_type': NotRequired[Literal['dailyNotionalVolume', 'dailyPremiumVolume']],
}, total=False)

DefillamaProtocolDefaultParams = TypedDict('DefillamaProtocolDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

DefillamaProtocolTextResponseParams = TypedDict('DefillamaProtocolTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

DefillamaProtocolStreamParams = TypedDict('DefillamaProtocolStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

DefillamaProtocolsDefaultParams = TypedDict('DefillamaProtocolsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DefillamaProtocolsTextResponseParams = TypedDict('DefillamaProtocolsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DefillamaProtocolsStreamParams = TypedDict('DefillamaProtocolsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DefillamaStablecoinChainsDefaultParams = TypedDict('DefillamaStablecoinChainsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DefillamaStablecoinChainsTextResponseParams = TypedDict('DefillamaStablecoinChainsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DefillamaStablecoinChainsStreamParams = TypedDict('DefillamaStablecoinChainsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DefillamaStablecoinChartsDefaultParams = TypedDict('DefillamaStablecoinChartsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'chain': NotRequired[str],
    'stablecoin': NotRequired[int],
}, total=False)

DefillamaStablecoinChartsTextResponseParams = TypedDict('DefillamaStablecoinChartsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'chain': NotRequired[str],
    'stablecoin': NotRequired[int],
}, total=False)

DefillamaStablecoinChartsStreamParams = TypedDict('DefillamaStablecoinChartsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'chain': NotRequired[str],
    'stablecoin': NotRequired[int],
}, total=False)

DefillamaStablecoinPricesDefaultParams = TypedDict('DefillamaStablecoinPricesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DefillamaStablecoinPricesTextResponseParams = TypedDict('DefillamaStablecoinPricesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DefillamaStablecoinPricesStreamParams = TypedDict('DefillamaStablecoinPricesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DefillamaStablecoinDefaultParams = TypedDict('DefillamaStablecoinDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'asset': Required[int],
    'chain': NotRequired[str],
    'start': NotRequired[int],
    'end': NotRequired[int],
    'include_bridged': NotRequired[bool],
}, total=False)

DefillamaStablecoinTextResponseParams = TypedDict('DefillamaStablecoinTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'asset': Required[int],
    'chain': NotRequired[str],
    'start': NotRequired[int],
    'end': NotRequired[int],
    'include_bridged': NotRequired[bool],
}, total=False)

DefillamaStablecoinStreamParams = TypedDict('DefillamaStablecoinStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'asset': Required[int],
    'chain': NotRequired[str],
    'start': NotRequired[int],
    'end': NotRequired[int],
    'include_bridged': NotRequired[bool],
}, total=False)

DefillamaStablecoinsDefaultParams = TypedDict('DefillamaStablecoinsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'include_prices': NotRequired[bool],
}, total=False)

DefillamaStablecoinsTextResponseParams = TypedDict('DefillamaStablecoinsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'include_prices': NotRequired[bool],
}, total=False)

DefillamaStablecoinsStreamParams = TypedDict('DefillamaStablecoinsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'include_prices': NotRequired[bool],
}, total=False)

DefillamaDexSummaryDefaultParams = TypedDict('DefillamaDexSummaryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

DefillamaDexSummaryTextResponseParams = TypedDict('DefillamaDexSummaryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

DefillamaDexSummaryStreamParams = TypedDict('DefillamaDexSummaryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

DefillamaFeeSummaryDefaultParams = TypedDict('DefillamaFeeSummaryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'data_type': NotRequired[Literal['dailyFees', 'dailyRevenue', 'dailyHoldersRevenue', 'dailyProtocolRevenue', 'dailyUserFees', 'dailySupplySideRevenue', 'dailyBribesRevenue', 'dailyTokenTaxes', 'dailyAppFees', 'dailyAppRevenue']],
}, total=False)

DefillamaFeeSummaryTextResponseParams = TypedDict('DefillamaFeeSummaryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'data_type': NotRequired[Literal['dailyFees', 'dailyRevenue', 'dailyHoldersRevenue', 'dailyProtocolRevenue', 'dailyUserFees', 'dailySupplySideRevenue', 'dailyBribesRevenue', 'dailyTokenTaxes', 'dailyAppFees', 'dailyAppRevenue']],
}, total=False)

DefillamaFeeSummaryStreamParams = TypedDict('DefillamaFeeSummaryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'data_type': NotRequired[Literal['dailyFees', 'dailyRevenue', 'dailyHoldersRevenue', 'dailyProtocolRevenue', 'dailyUserFees', 'dailySupplySideRevenue', 'dailyBribesRevenue', 'dailyTokenTaxes', 'dailyAppFees', 'dailyAppRevenue']],
}, total=False)

DefillamaOptionsSummaryDefaultParams = TypedDict('DefillamaOptionsSummaryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
    'data_type': NotRequired[Literal['dailyNotionalVolume', 'dailyPremiumVolume']],
}, total=False)

DefillamaOptionsSummaryTextResponseParams = TypedDict('DefillamaOptionsSummaryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
    'data_type': NotRequired[Literal['dailyNotionalVolume', 'dailyPremiumVolume']],
}, total=False)

DefillamaOptionsSummaryStreamParams = TypedDict('DefillamaOptionsSummaryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
    'data_type': NotRequired[Literal['dailyNotionalVolume', 'dailyPremiumVolume']],
}, total=False)

DefillamaTvlDefaultParams = TypedDict('DefillamaTvlDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

DefillamaTvlTextResponseParams = TypedDict('DefillamaTvlTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

DefillamaTvlStreamParams = TypedDict('DefillamaTvlStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

DefillamaPoolChartDefaultParams = TypedDict('DefillamaPoolChartDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'pool_id': Required[str],
}, total=False)

DefillamaPoolChartTextResponseParams = TypedDict('DefillamaPoolChartTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'pool_id': Required[str],
}, total=False)

DefillamaPoolChartStreamParams = TypedDict('DefillamaPoolChartStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'pool_id': Required[str],
}, total=False)
