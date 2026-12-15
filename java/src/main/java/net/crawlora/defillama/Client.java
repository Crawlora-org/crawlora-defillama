package net.crawlora.defillama;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the DefiLlama endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 27;
    public static final List<String> OPERATION_IDS = List.of(
            "defillama-block",
            "defillama-categories",
            "defillama-chain-history",
            "defillama-chain-tvl-history",
            "defillama-chains",
            "defillama-coin-chart",
            "defillama-coin-percentage",
            "defillama-coin-prices",
            "defillama-coin-prices-batch-history",
            "defillama-coin-prices-first",
            "defillama-coin-prices-historical",
            "defillama-dex-summary",
            "defillama-dexs",
            "defillama-fee-summary",
            "defillama-fees",
            "defillama-open-interest",
            "defillama-options",
            "defillama-options-summary",
            "defillama-pool-chart",
            "defillama-protocol",
            "defillama-protocols",
            "defillama-stablecoin",
            "defillama-stablecoin-chains",
            "defillama-stablecoin-charts",
            "defillama-stablecoin-prices",
            "defillama-stablecoins",
            "defillama-tvl"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("defillama-categories", new Operation("defillama-categories", "GET", "/defillama/categories", Map.of(), List.of("application/json")));
        operations.put("defillama-chains", new Operation("defillama-chains", "GET", "/defillama/chains", Map.of(), List.of("application/json")));
        operations.put("defillama-chain-tvl-history", new Operation("defillama-chain-tvl-history", "GET", "/defillama/chains/history", Map.of(), List.of("application/json")));
        operations.put("defillama-chain-history", new Operation("defillama-chain-history", "GET", "/defillama/chains/{chain}/history", Map.ofEntries(Map.entry("chain", new Param("chain", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("defillama-block", new Operation("defillama-block", "GET", "/defillama/coins/block/{chain}/{timestamp}", Map.ofEntries(Map.entry("chain", new Param("chain", "path", true, "string", List.of(), "csv")), Map.entry("timestamp", new Param("timestamp", "path", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("defillama-coin-chart", new Operation("defillama-coin-chart", "GET", "/defillama/coins/chart", Map.ofEntries(Map.entry("coins", new Param("coins", "query", true, "string", List.of(), "csv")), Map.entry("start", new Param("start", "query", false, "integer", List.of(), "csv")), Map.entry("end", new Param("end", "query", false, "integer", List.of(), "csv")), Map.entry("span", new Param("span", "query", false, "integer", List.of(), "csv")), Map.entry("period", new Param("period", "query", false, "string", List.of("1m", "5m", "15m", "30m", "1h", "2h", "4h", "6h", "12h", "1d", "2d", "3d", "1w", "2w", "3w", "1M", "2M", "3M", "6M", "12M"), "csv"))), List.of("application/json")));
        operations.put("defillama-coin-percentage", new Operation("defillama-coin-percentage", "GET", "/defillama/coins/percentage", Map.ofEntries(Map.entry("coins", new Param("coins", "query", true, "string", List.of(), "csv")), Map.entry("timestamp", new Param("timestamp", "query", false, "integer", List.of(), "csv")), Map.entry("look_forward", new Param("look_forward", "query", false, "boolean", List.of(), "csv")), Map.entry("period", new Param("period", "query", false, "string", List.of("5m", "15m", "30m", "1h", "2h", "4h", "6h", "12h", "1d", "2d", "3d", "1w", "2w", "3w", "2M", "3M", "6M", "12M"), "csv"))), List.of("application/json")));
        operations.put("defillama-coin-prices", new Operation("defillama-coin-prices", "GET", "/defillama/coins/prices", Map.ofEntries(Map.entry("coins", new Param("coins", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("defillama-coin-prices-batch-history", new Operation("defillama-coin-prices-batch-history", "GET", "/defillama/coins/prices/batch", Map.ofEntries(Map.entry("coins", new Param("coins", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("defillama-coin-prices-first", new Operation("defillama-coin-prices-first", "GET", "/defillama/coins/prices/first", Map.ofEntries(Map.entry("coins", new Param("coins", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("defillama-coin-prices-historical", new Operation("defillama-coin-prices-historical", "GET", "/defillama/coins/prices/historical", Map.ofEntries(Map.entry("coins", new Param("coins", "query", true, "string", List.of(), "csv")), Map.entry("timestamp", new Param("timestamp", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("defillama-dexs", new Operation("defillama-dexs", "GET", "/defillama/overview/dexs", Map.ofEntries(Map.entry("chain", new Param("chain", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("defillama-fees", new Operation("defillama-fees", "GET", "/defillama/overview/fees", Map.ofEntries(Map.entry("chain", new Param("chain", "query", false, "string", List.of(), "csv")), Map.entry("data_type", new Param("data_type", "query", false, "string", List.of("dailyFees", "dailyRevenue", "dailyHoldersRevenue", "dailyProtocolRevenue", "dailyUserFees", "dailySupplySideRevenue", "dailyBribesRevenue", "dailyTokenTaxes", "dailyAppFees", "dailyAppRevenue"), "csv"))), List.of("application/json")));
        operations.put("defillama-open-interest", new Operation("defillama-open-interest", "GET", "/defillama/overview/open-interest", Map.ofEntries(Map.entry("chain", new Param("chain", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("defillama-options", new Operation("defillama-options", "GET", "/defillama/overview/options", Map.ofEntries(Map.entry("chain", new Param("chain", "query", false, "string", List.of(), "csv")), Map.entry("data_type", new Param("data_type", "query", false, "string", List.of("dailyNotionalVolume", "dailyPremiumVolume"), "csv"))), List.of("application/json")));
        operations.put("defillama-protocol", new Operation("defillama-protocol", "GET", "/defillama/protocol/{slug}", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("defillama-protocols", new Operation("defillama-protocols", "GET", "/defillama/protocols", Map.of(), List.of("application/json")));
        operations.put("defillama-stablecoin-chains", new Operation("defillama-stablecoin-chains", "GET", "/defillama/stablecoin/chains", Map.of(), List.of("application/json")));
        operations.put("defillama-stablecoin-charts", new Operation("defillama-stablecoin-charts", "GET", "/defillama/stablecoin/charts", Map.ofEntries(Map.entry("chain", new Param("chain", "query", false, "string", List.of(), "csv")), Map.entry("stablecoin", new Param("stablecoin", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("defillama-stablecoin-prices", new Operation("defillama-stablecoin-prices", "GET", "/defillama/stablecoin/prices", Map.of(), List.of("application/json")));
        operations.put("defillama-stablecoin", new Operation("defillama-stablecoin", "GET", "/defillama/stablecoin/{asset}", Map.ofEntries(Map.entry("asset", new Param("asset", "path", true, "integer", List.of(), "csv")), Map.entry("chain", new Param("chain", "query", false, "string", List.of(), "csv")), Map.entry("start", new Param("start", "query", false, "integer", List.of(), "csv")), Map.entry("end", new Param("end", "query", false, "integer", List.of(), "csv")), Map.entry("include_bridged", new Param("include_bridged", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("defillama-stablecoins", new Operation("defillama-stablecoins", "GET", "/defillama/stablecoins", Map.ofEntries(Map.entry("include_prices", new Param("include_prices", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("defillama-dex-summary", new Operation("defillama-dex-summary", "GET", "/defillama/summary/dexs/{slug}", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("defillama-fee-summary", new Operation("defillama-fee-summary", "GET", "/defillama/summary/fees/{slug}", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv")), Map.entry("data_type", new Param("data_type", "query", false, "string", List.of("dailyFees", "dailyRevenue", "dailyHoldersRevenue", "dailyProtocolRevenue", "dailyUserFees", "dailySupplySideRevenue", "dailyBribesRevenue", "dailyTokenTaxes", "dailyAppFees", "dailyAppRevenue"), "csv"))), List.of("application/json")));
        operations.put("defillama-options-summary", new Operation("defillama-options-summary", "GET", "/defillama/summary/options/{slug}", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv")), Map.entry("data_type", new Param("data_type", "query", false, "string", List.of("dailyNotionalVolume", "dailyPremiumVolume"), "csv"))), List.of("application/json")));
        operations.put("defillama-tvl", new Operation("defillama-tvl", "GET", "/defillama/tvl/{slug}", Map.ofEntries(Map.entry("slug", new Param("slug", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("defillama-pool-chart", new Operation("defillama-pool-chart", "GET", "/defillama/yields/pool/{pool_id}", Map.ofEntries(Map.entry("pool_id", new Param("pool_id", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown DefiLlama operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object categories(Map<String, ?> params) { return request("defillama-categories", params); }
    public Object chains(Map<String, ?> params) { return request("defillama-chains", params); }
    public Object chainTvlHistory(Map<String, ?> params) { return request("defillama-chain-tvl-history", params); }
    public Object chainHistory(Map<String, ?> params) { return request("defillama-chain-history", params); }
    public Object block(Map<String, ?> params) { return request("defillama-block", params); }
    public Object coinChart(Map<String, ?> params) { return request("defillama-coin-chart", params); }
    public Object coinPercentage(Map<String, ?> params) { return request("defillama-coin-percentage", params); }
    public Object coinPrices(Map<String, ?> params) { return request("defillama-coin-prices", params); }
    public Object coinPricesBatchHistory(Map<String, ?> params) { return request("defillama-coin-prices-batch-history", params); }
    public Object coinPricesFirst(Map<String, ?> params) { return request("defillama-coin-prices-first", params); }
    public Object coinPricesHistorical(Map<String, ?> params) { return request("defillama-coin-prices-historical", params); }
    public Object dexs(Map<String, ?> params) { return request("defillama-dexs", params); }
    public Object fees(Map<String, ?> params) { return request("defillama-fees", params); }
    public Object openInterest(Map<String, ?> params) { return request("defillama-open-interest", params); }
    public Object options(Map<String, ?> params) { return request("defillama-options", params); }
    public Object protocol(Map<String, ?> params) { return request("defillama-protocol", params); }
    public Object protocols(Map<String, ?> params) { return request("defillama-protocols", params); }
    public Object stablecoinChains(Map<String, ?> params) { return request("defillama-stablecoin-chains", params); }
    public Object stablecoinCharts(Map<String, ?> params) { return request("defillama-stablecoin-charts", params); }
    public Object stablecoinPrices(Map<String, ?> params) { return request("defillama-stablecoin-prices", params); }
    public Object stablecoin(Map<String, ?> params) { return request("defillama-stablecoin", params); }
    public Object stablecoins(Map<String, ?> params) { return request("defillama-stablecoins", params); }
    public Object dexSummary(Map<String, ?> params) { return request("defillama-dex-summary", params); }
    public Object feeSummary(Map<String, ?> params) { return request("defillama-fee-summary", params); }
    public Object optionsSummary(Map<String, ?> params) { return request("defillama-options-summary", params); }
    public Object tvl(Map<String, ?> params) { return request("defillama-tvl", params); }
    public Object poolChart(Map<String, ?> params) { return request("defillama-pool-chart", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
