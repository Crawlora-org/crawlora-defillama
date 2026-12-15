"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class DefiLlamaClient(CrawloraClient):
    """Synchronous DefiLlama API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-defillama-python/0.1.0')
        super().__init__(*args, **kwargs)

    def categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('defillama-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def chains(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('defillama-chains', params, response_type=response_type, timeout=timeout, headers=headers)

    def chain_tvl_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('defillama-chain-tvl-history', params, response_type=response_type, timeout=timeout, headers=headers)

    def chain_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('defillama-chain-history', params, response_type=response_type, timeout=timeout, headers=headers)

    def block(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('defillama-block', params, response_type=response_type, timeout=timeout, headers=headers)

    def coin_chart(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('defillama-coin-chart', params, response_type=response_type, timeout=timeout, headers=headers)

    def coin_percentage(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('defillama-coin-percentage', params, response_type=response_type, timeout=timeout, headers=headers)

    def coin_prices(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('defillama-coin-prices', params, response_type=response_type, timeout=timeout, headers=headers)

    def coin_prices_batch_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('defillama-coin-prices-batch-history', params, response_type=response_type, timeout=timeout, headers=headers)

    def coin_prices_first(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('defillama-coin-prices-first', params, response_type=response_type, timeout=timeout, headers=headers)

    def coin_prices_historical(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('defillama-coin-prices-historical', params, response_type=response_type, timeout=timeout, headers=headers)

    def dexs(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('defillama-dexs', params, response_type=response_type, timeout=timeout, headers=headers)

    def fees(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('defillama-fees', params, response_type=response_type, timeout=timeout, headers=headers)

    def open_interest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('defillama-open-interest', params, response_type=response_type, timeout=timeout, headers=headers)

    def options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('defillama-options', params, response_type=response_type, timeout=timeout, headers=headers)

    def protocol(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('defillama-protocol', params, response_type=response_type, timeout=timeout, headers=headers)

    def protocols(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('defillama-protocols', params, response_type=response_type, timeout=timeout, headers=headers)

    def stablecoin_chains(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('defillama-stablecoin-chains', params, response_type=response_type, timeout=timeout, headers=headers)

    def stablecoin_charts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('defillama-stablecoin-charts', params, response_type=response_type, timeout=timeout, headers=headers)

    def stablecoin_prices(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('defillama-stablecoin-prices', params, response_type=response_type, timeout=timeout, headers=headers)

    def stablecoin(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('defillama-stablecoin', params, response_type=response_type, timeout=timeout, headers=headers)

    def stablecoins(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('defillama-stablecoins', params, response_type=response_type, timeout=timeout, headers=headers)

    def dex_summary(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('defillama-dex-summary', params, response_type=response_type, timeout=timeout, headers=headers)

    def fee_summary(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('defillama-fee-summary', params, response_type=response_type, timeout=timeout, headers=headers)

    def options_summary(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('defillama-options-summary', params, response_type=response_type, timeout=timeout, headers=headers)

    def tvl(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('defillama-tvl', params, response_type=response_type, timeout=timeout, headers=headers)

    def pool_chart(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('defillama-pool-chart', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncDefiLlamaClient(AsyncCrawloraClient):
    """Asynchronous DefiLlama API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-defillama-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('defillama-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def chains(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('defillama-chains', params, response_type=response_type, timeout=timeout, headers=headers)

    async def chain_tvl_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('defillama-chain-tvl-history', params, response_type=response_type, timeout=timeout, headers=headers)

    async def chain_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('defillama-chain-history', params, response_type=response_type, timeout=timeout, headers=headers)

    async def block(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('defillama-block', params, response_type=response_type, timeout=timeout, headers=headers)

    async def coin_chart(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('defillama-coin-chart', params, response_type=response_type, timeout=timeout, headers=headers)

    async def coin_percentage(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('defillama-coin-percentage', params, response_type=response_type, timeout=timeout, headers=headers)

    async def coin_prices(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('defillama-coin-prices', params, response_type=response_type, timeout=timeout, headers=headers)

    async def coin_prices_batch_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('defillama-coin-prices-batch-history', params, response_type=response_type, timeout=timeout, headers=headers)

    async def coin_prices_first(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('defillama-coin-prices-first', params, response_type=response_type, timeout=timeout, headers=headers)

    async def coin_prices_historical(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('defillama-coin-prices-historical', params, response_type=response_type, timeout=timeout, headers=headers)

    async def dexs(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('defillama-dexs', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fees(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('defillama-fees', params, response_type=response_type, timeout=timeout, headers=headers)

    async def open_interest(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('defillama-open-interest', params, response_type=response_type, timeout=timeout, headers=headers)

    async def options(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('defillama-options', params, response_type=response_type, timeout=timeout, headers=headers)

    async def protocol(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('defillama-protocol', params, response_type=response_type, timeout=timeout, headers=headers)

    async def protocols(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('defillama-protocols', params, response_type=response_type, timeout=timeout, headers=headers)

    async def stablecoin_chains(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('defillama-stablecoin-chains', params, response_type=response_type, timeout=timeout, headers=headers)

    async def stablecoin_charts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('defillama-stablecoin-charts', params, response_type=response_type, timeout=timeout, headers=headers)

    async def stablecoin_prices(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('defillama-stablecoin-prices', params, response_type=response_type, timeout=timeout, headers=headers)

    async def stablecoin(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('defillama-stablecoin', params, response_type=response_type, timeout=timeout, headers=headers)

    async def stablecoins(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('defillama-stablecoins', params, response_type=response_type, timeout=timeout, headers=headers)

    async def dex_summary(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('defillama-dex-summary', params, response_type=response_type, timeout=timeout, headers=headers)

    async def fee_summary(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('defillama-fee-summary', params, response_type=response_type, timeout=timeout, headers=headers)

    async def options_summary(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('defillama-options-summary', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tvl(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('defillama-tvl', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pool_chart(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('defillama-pool-chart', params, response_type=response_type, timeout=timeout, headers=headers)
