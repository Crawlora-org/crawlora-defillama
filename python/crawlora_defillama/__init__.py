"""Typed DefiLlama client for the Crawlora hosted API."""

from .platform import DefiLlamaClient, AsyncDefiLlamaClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = DefiLlamaClient
AsyncClient = AsyncDefiLlamaClient
__version__ = '0.1.0'
DISPLAY_NAME = 'DefiLlama'
PLATFORM = 'defillama'
CONTRACT_REVISION = 'sha256:282801ad79f90d03937a6d877d8ed1636dc634928c23f596afc7f4c2479ce227'

__all__ = [
    "DefiLlamaClient", "AsyncDefiLlamaClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
