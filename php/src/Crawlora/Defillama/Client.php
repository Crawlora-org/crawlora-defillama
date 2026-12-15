<?php

declare(strict_types=1);

namespace Crawlora\Defillama;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'defillama';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 27;
    public const OPERATION_IDS = ["defillama-block", "defillama-categories", "defillama-chain-history", "defillama-chain-tvl-history", "defillama-chains", "defillama-coin-chart", "defillama-coin-percentage", "defillama-coin-prices", "defillama-coin-prices-batch-history", "defillama-coin-prices-first", "defillama-coin-prices-historical", "defillama-dex-summary", "defillama-dexs", "defillama-fee-summary", "defillama-fees", "defillama-open-interest", "defillama-options", "defillama-options-summary", "defillama-pool-chart", "defillama-protocol", "defillama-protocols", "defillama-stablecoin", "defillama-stablecoin-chains", "defillama-stablecoin-charts", "defillama-stablecoin-prices", "defillama-stablecoins", "defillama-tvl"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"defillama-block": {"bodyParam": null, "bodyRequired": false, "id": "defillama-block", "method": "GET", "params": [{"description": "Chain identifier such as ethereum", "in": "path", "name": "chain", "required": true, "type": "string", "x-example": "ethereum"}, {"description": "UNIX timestamp in seconds", "in": "path", "name": "timestamp", "required": true, "type": "integer", "x-example": 1603964988}], "path": "/defillama/coins/block/{chain}/{timestamp}", "pathParams": ["chain", "timestamp"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "defillama-categories": {"bodyParam": null, "bodyRequired": false, "id": "defillama-categories", "method": "GET", "params": [], "path": "/defillama/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "defillama-chain-history": {"bodyParam": null, "bodyRequired": false, "id": "defillama-chain-history", "method": "GET", "params": [{"description": "Chain name as DefiLlama publishes it; case-insensitive", "in": "path", "name": "chain", "required": true, "type": "string", "x-example": "Ethereum"}], "path": "/defillama/chains/{chain}/history", "pathParams": ["chain"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "defillama-chain-tvl-history": {"bodyParam": null, "bodyRequired": false, "id": "defillama-chain-tvl-history", "method": "GET", "params": [], "path": "/defillama/chains/history", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "defillama-chains": {"bodyParam": null, "bodyRequired": false, "id": "defillama-chains", "method": "GET", "params": [], "path": "/defillama/chains", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "defillama-coin-chart": {"bodyParam": null, "bodyRequired": false, "id": "defillama-coin-chart", "method": "GET", "params": [{"description": "Comma-separated {chain}:{address} coin list", "in": "query", "name": "coins", "required": true, "type": "string", "x-example": "coingecko:bitcoin"}, {"description": "Earliest UNIX timestamp in seconds", "in": "query", "name": "start", "type": "integer", "x-example": 1700000000}, {"description": "Latest UNIX timestamp in seconds", "in": "query", "name": "end", "type": "integer", "x-example": 1702000000}, {"description": "Number of data points, 0 to 500", "in": "query", "name": "span", "type": "integer", "x-example": 10}, {"description": "Spacing between points", "enum": ["1m", "5m", "15m", "30m", "1h", "2h", "4h", "6h", "12h", "1d", "2d", "3d", "1w", "2w", "3w", "1M", "2M", "3M", "6M", "12M"], "in": "query", "name": "period", "type": "string"}], "path": "/defillama/coins/chart", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "coins", "required": true, "type": "string"}, {"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "end", "type": "integer"}, {"in": "query", "name": "span", "type": "integer"}, {"enum": ["1m", "5m", "15m", "30m", "1h", "2h", "4h", "6h", "12h", "1d", "2d", "3d", "1w", "2w", "3w", "1M", "2M", "3M", "6M", "12M"], "in": "query", "name": "period", "type": "string"}], "security": ["ApiKeyAuth"]}, "defillama-coin-percentage": {"bodyParam": null, "bodyRequired": false, "id": "defillama-coin-percentage", "method": "GET", "params": [{"description": "Comma-separated {chain}:{address} coin list", "in": "query", "name": "coins", "required": true, "type": "string", "x-example": "coingecko:bitcoin"}, {"description": "UNIX timestamp in seconds; defaults to now", "in": "query", "name": "timestamp", "type": "integer", "x-example": 1700000000}, {"description": "Measure the window after the timestamp instead of before it; needs timestamp, otherwise the upstream returns no data", "in": "query", "name": "look_forward", "type": "boolean", "x-example": false}, {"description": "Window between data points", "enum": ["5m", "15m", "30m", "1h", "2h", "4h", "6h", "12h", "1d", "2d", "3d", "1w", "2w", "3w", "2M", "3M", "6M", "12M"], "in": "query", "name": "period", "type": "string"}], "path": "/defillama/coins/percentage", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "coins", "required": true, "type": "string"}, {"in": "query", "name": "timestamp", "type": "integer"}, {"in": "query", "name": "look_forward", "type": "boolean"}, {"enum": ["5m", "15m", "30m", "1h", "2h", "4h", "6h", "12h", "1d", "2d", "3d", "1w", "2w", "3w", "2M", "3M", "6M", "12M"], "in": "query", "name": "period", "type": "string"}], "security": ["ApiKeyAuth"]}, "defillama-coin-prices": {"bodyParam": null, "bodyRequired": false, "id": "defillama-coin-prices", "method": "GET", "params": [{"description": "Comma-separated {chain}:{address} coin list", "in": "query", "name": "coins", "required": true, "type": "string", "x-example": "coingecko:bitcoin,ethereum:0xdF574c24545E5FfEcb9a659c229253D4111d87e1"}], "path": "/defillama/coins/prices", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "coins", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "defillama-coin-prices-batch-history": {"bodyParam": null, "bodyRequired": false, "id": "defillama-coin-prices-batch-history", "method": "GET", "params": [{"description": "JSON object of {chain}:{address} specs to UNIX timestamp arrays", "in": "query", "name": "coins", "required": true, "type": "string", "x-example": "{\"coingecko:ethereum\":[1666869543]}"}], "path": "/defillama/coins/prices/batch", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "coins", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "defillama-coin-prices-first": {"bodyParam": null, "bodyRequired": false, "id": "defillama-coin-prices-first", "method": "GET", "params": [{"description": "Comma-separated {chain}:{address} coin list", "in": "query", "name": "coins", "required": true, "type": "string", "x-example": "coingecko:bitcoin"}], "path": "/defillama/coins/prices/first", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "coins", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "defillama-coin-prices-historical": {"bodyParam": null, "bodyRequired": false, "id": "defillama-coin-prices-historical", "method": "GET", "params": [{"description": "Comma-separated {chain}:{address} coin list", "in": "query", "name": "coins", "required": true, "type": "string", "x-example": "coingecko:bitcoin"}, {"description": "UNIX timestamp in seconds", "in": "query", "name": "timestamp", "required": true, "type": "integer", "x-example": 1648680149}], "path": "/defillama/coins/prices/historical", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "coins", "required": true, "type": "string"}, {"in": "query", "name": "timestamp", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "defillama-dex-summary": {"bodyParam": null, "bodyRequired": false, "id": "defillama-dex-summary", "method": "GET", "params": [{"description": "DefiLlama DEX protocol slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "uniswap"}], "path": "/defillama/summary/dexs/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "defillama-dexs": {"bodyParam": null, "bodyRequired": false, "id": "defillama-dexs", "method": "GET", "params": [{"description": "Chain name to scope the overview; omit for all chains", "in": "query", "name": "chain", "type": "string", "x-example": "Ethereum"}], "path": "/defillama/overview/dexs", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "chain", "type": "string"}], "security": ["ApiKeyAuth"]}, "defillama-fee-summary": {"bodyParam": null, "bodyRequired": false, "id": "defillama-fee-summary", "method": "GET", "params": [{"description": "DefiLlama protocol slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "uniswap"}, {"description": "Fee metric", "enum": ["dailyFees", "dailyRevenue", "dailyHoldersRevenue", "dailyProtocolRevenue", "dailyUserFees", "dailySupplySideRevenue", "dailyBribesRevenue", "dailyTokenTaxes", "dailyAppFees", "dailyAppRevenue"], "in": "query", "name": "data_type", "type": "string"}], "path": "/defillama/summary/fees/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"enum": ["dailyFees", "dailyRevenue", "dailyHoldersRevenue", "dailyProtocolRevenue", "dailyUserFees", "dailySupplySideRevenue", "dailyBribesRevenue", "dailyTokenTaxes", "dailyAppFees", "dailyAppRevenue"], "in": "query", "name": "data_type", "type": "string"}], "security": ["ApiKeyAuth"]}, "defillama-fees": {"bodyParam": null, "bodyRequired": false, "id": "defillama-fees", "method": "GET", "params": [{"description": "Chain name to scope the overview; omit for all chains", "in": "query", "name": "chain", "type": "string", "x-example": "Ethereum"}, {"description": "Fee metric", "enum": ["dailyFees", "dailyRevenue", "dailyHoldersRevenue", "dailyProtocolRevenue", "dailyUserFees", "dailySupplySideRevenue", "dailyBribesRevenue", "dailyTokenTaxes", "dailyAppFees", "dailyAppRevenue"], "in": "query", "name": "data_type", "type": "string"}], "path": "/defillama/overview/fees", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "chain", "type": "string"}, {"enum": ["dailyFees", "dailyRevenue", "dailyHoldersRevenue", "dailyProtocolRevenue", "dailyUserFees", "dailySupplySideRevenue", "dailyBribesRevenue", "dailyTokenTaxes", "dailyAppFees", "dailyAppRevenue"], "in": "query", "name": "data_type", "type": "string"}], "security": ["ApiKeyAuth"]}, "defillama-open-interest": {"bodyParam": null, "bodyRequired": false, "id": "defillama-open-interest", "method": "GET", "params": [{"description": "Chain name to scope the overview; omit for all chains", "in": "query", "name": "chain", "type": "string", "x-example": "Ethereum"}], "path": "/defillama/overview/open-interest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "chain", "type": "string"}], "security": ["ApiKeyAuth"]}, "defillama-options": {"bodyParam": null, "bodyRequired": false, "id": "defillama-options", "method": "GET", "params": [{"description": "Chain name to scope the overview; omit for all chains", "in": "query", "name": "chain", "type": "string", "x-example": "Ethereum"}, {"description": "Options volume metric", "enum": ["dailyNotionalVolume", "dailyPremiumVolume"], "in": "query", "name": "data_type", "type": "string"}], "path": "/defillama/overview/options", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "chain", "type": "string"}, {"enum": ["dailyNotionalVolume", "dailyPremiumVolume"], "in": "query", "name": "data_type", "type": "string"}], "security": ["ApiKeyAuth"]}, "defillama-options-summary": {"bodyParam": null, "bodyRequired": false, "id": "defillama-options-summary", "method": "GET", "params": [{"description": "DefiLlama options venue slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "derive"}, {"description": "Options volume metric", "enum": ["dailyNotionalVolume", "dailyPremiumVolume"], "in": "query", "name": "data_type", "type": "string"}], "path": "/defillama/summary/options/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"enum": ["dailyNotionalVolume", "dailyPremiumVolume"], "in": "query", "name": "data_type", "type": "string"}], "security": ["ApiKeyAuth"]}, "defillama-pool-chart": {"bodyParam": null, "bodyRequired": false, "id": "defillama-pool-chart", "method": "GET", "params": [{"description": "Yield pool id from /defillama/yields/pools", "in": "path", "name": "pool_id", "required": true, "type": "string", "x-example": "747c1d2a-c668-4682-b9f9-296708a3dd90"}], "path": "/defillama/yields/pool/{pool_id}", "pathParams": ["pool_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "defillama-protocol": {"bodyParam": null, "bodyRequired": false, "id": "defillama-protocol", "method": "GET", "params": [{"description": "DefiLlama protocol slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "uniswap"}], "path": "/defillama/protocol/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "defillama-protocols": {"bodyParam": null, "bodyRequired": false, "id": "defillama-protocols", "method": "GET", "params": [], "path": "/defillama/protocols", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "defillama-stablecoin": {"bodyParam": null, "bodyRequired": false, "id": "defillama-stablecoin", "method": "GET", "params": [{"description": "DefiLlama stablecoin id from /defillama/stablecoins", "in": "path", "name": "asset", "required": true, "type": "integer", "x-example": 1}, {"description": "Keep one chain in chainBalances and currentChainBalances, case-insensitive; names come from /defillama/stablecoin/chains", "in": "query", "name": "chain", "type": "string", "x-example": "Ethereum"}, {"description": "Keep dated points at or after this UNIX timestamp in seconds", "in": "query", "name": "start", "type": "integer", "x-example": 1767225600}, {"description": "Keep dated points at or before this UNIX timestamp in seconds", "in": "query", "name": "end", "type": "integer", "x-example": 1769904000}, {"default": true, "description": "Set false to drop the bridgedTo breakdown from dated points", "in": "query", "name": "include_bridged", "type": "boolean"}], "path": "/defillama/stablecoin/{asset}", "pathParams": ["asset"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "chain", "type": "string"}, {"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "end", "type": "integer"}, {"in": "query", "name": "include_bridged", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "defillama-stablecoin-chains": {"bodyParam": null, "bodyRequired": false, "id": "defillama-stablecoin-chains", "method": "GET", "params": [], "path": "/defillama/stablecoin/chains", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "defillama-stablecoin-charts": {"bodyParam": null, "bodyRequired": false, "id": "defillama-stablecoin-charts", "method": "GET", "params": [{"description": "Chain name, case-insensitive; omit for all chains", "in": "query", "name": "chain", "type": "string", "x-example": "Ethereum"}, {"description": "Stablecoin id from /defillama/stablecoins", "in": "query", "name": "stablecoin", "type": "integer", "x-example": 1}], "path": "/defillama/stablecoin/charts", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "chain", "type": "string"}, {"in": "query", "name": "stablecoin", "type": "integer"}], "security": ["ApiKeyAuth"]}, "defillama-stablecoin-prices": {"bodyParam": null, "bodyRequired": false, "id": "defillama-stablecoin-prices", "method": "GET", "params": [], "path": "/defillama/stablecoin/prices", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "defillama-stablecoins": {"bodyParam": null, "bodyRequired": false, "id": "defillama-stablecoins", "method": "GET", "params": [{"description": "Include current stablecoin prices", "in": "query", "name": "include_prices", "type": "boolean", "x-example": true}], "path": "/defillama/stablecoins", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "include_prices", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "defillama-tvl": {"bodyParam": null, "bodyRequired": false, "id": "defillama-tvl", "method": "GET", "params": [{"description": "DefiLlama protocol slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "uniswap"}], "path": "/defillama/tvl/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-defillama-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("defillama-categories", $params, $responseType);
    }
    public function chains(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("defillama-chains", $params, $responseType);
    }
    public function chain_tvl_history(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("defillama-chain-tvl-history", $params, $responseType);
    }
    public function chain_history(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("defillama-chain-history", $params, $responseType);
    }
    public function block(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("defillama-block", $params, $responseType);
    }
    public function coin_chart(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("defillama-coin-chart", $params, $responseType);
    }
    public function coin_percentage(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("defillama-coin-percentage", $params, $responseType);
    }
    public function coin_prices(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("defillama-coin-prices", $params, $responseType);
    }
    public function coin_prices_batch_history(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("defillama-coin-prices-batch-history", $params, $responseType);
    }
    public function coin_prices_first(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("defillama-coin-prices-first", $params, $responseType);
    }
    public function coin_prices_historical(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("defillama-coin-prices-historical", $params, $responseType);
    }
    public function dexs(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("defillama-dexs", $params, $responseType);
    }
    public function fees(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("defillama-fees", $params, $responseType);
    }
    public function open_interest(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("defillama-open-interest", $params, $responseType);
    }
    public function options(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("defillama-options", $params, $responseType);
    }
    public function protocol(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("defillama-protocol", $params, $responseType);
    }
    public function protocols(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("defillama-protocols", $params, $responseType);
    }
    public function stablecoin_chains(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("defillama-stablecoin-chains", $params, $responseType);
    }
    public function stablecoin_charts(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("defillama-stablecoin-charts", $params, $responseType);
    }
    public function stablecoin_prices(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("defillama-stablecoin-prices", $params, $responseType);
    }
    public function stablecoin(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("defillama-stablecoin", $params, $responseType);
    }
    public function stablecoins(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("defillama-stablecoins", $params, $responseType);
    }
    public function dex_summary(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("defillama-dex-summary", $params, $responseType);
    }
    public function fee_summary(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("defillama-fee-summary", $params, $responseType);
    }
    public function options_summary(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("defillama-options-summary", $params, $responseType);
    }
    public function tvl(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("defillama-tvl", $params, $responseType);
    }
    public function pool_chart(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("defillama-pool-chart", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
