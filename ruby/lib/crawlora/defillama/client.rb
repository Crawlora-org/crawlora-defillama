require "json"
require "net/http"
require "uri"

module Crawlora
  module Defillama
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"defillama-block": {"bodyParam": null, "bodyRequired": false, "id": "defillama-block", "method": "GET", "params": [{"description": "Chain identifier such as ethereum", "in": "path", "name": "chain", "required": true, "type": "string", "x-example": "ethereum"}, {"description": "UNIX timestamp in seconds", "in": "path", "name": "timestamp", "required": true, "type": "integer", "x-example": 1603964988}], "path": "/defillama/coins/block/{chain}/{timestamp}", "pathParams": ["chain", "timestamp"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "defillama-categories": {"bodyParam": null, "bodyRequired": false, "id": "defillama-categories", "method": "GET", "params": [], "path": "/defillama/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "defillama-chain-history": {"bodyParam": null, "bodyRequired": false, "id": "defillama-chain-history", "method": "GET", "params": [{"description": "Chain name as DefiLlama publishes it; case-insensitive", "in": "path", "name": "chain", "required": true, "type": "string", "x-example": "Ethereum"}], "path": "/defillama/chains/{chain}/history", "pathParams": ["chain"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "defillama-chain-tvl-history": {"bodyParam": null, "bodyRequired": false, "id": "defillama-chain-tvl-history", "method": "GET", "params": [], "path": "/defillama/chains/history", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "defillama-chains": {"bodyParam": null, "bodyRequired": false, "id": "defillama-chains", "method": "GET", "params": [], "path": "/defillama/chains", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "defillama-coin-chart": {"bodyParam": null, "bodyRequired": false, "id": "defillama-coin-chart", "method": "GET", "params": [{"description": "Comma-separated {chain}:{address} coin list", "in": "query", "name": "coins", "required": true, "type": "string", "x-example": "coingecko:bitcoin"}, {"description": "Earliest UNIX timestamp in seconds", "in": "query", "name": "start", "type": "integer", "x-example": 1700000000}, {"description": "Latest UNIX timestamp in seconds", "in": "query", "name": "end", "type": "integer", "x-example": 1702000000}, {"description": "Number of data points, 0 to 500", "in": "query", "name": "span", "type": "integer", "x-example": 10}, {"description": "Spacing between points", "enum": ["1m", "5m", "15m", "30m", "1h", "2h", "4h", "6h", "12h", "1d", "2d", "3d", "1w", "2w", "3w", "1M", "2M", "3M", "6M", "12M"], "in": "query", "name": "period", "type": "string"}], "path": "/defillama/coins/chart", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "coins", "required": true, "type": "string"}, {"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "end", "type": "integer"}, {"in": "query", "name": "span", "type": "integer"}, {"enum": ["1m", "5m", "15m", "30m", "1h", "2h", "4h", "6h", "12h", "1d", "2d", "3d", "1w", "2w", "3w", "1M", "2M", "3M", "6M", "12M"], "in": "query", "name": "period", "type": "string"}], "security": ["ApiKeyAuth"]}, "defillama-coin-percentage": {"bodyParam": null, "bodyRequired": false, "id": "defillama-coin-percentage", "method": "GET", "params": [{"description": "Comma-separated {chain}:{address} coin list", "in": "query", "name": "coins", "required": true, "type": "string", "x-example": "coingecko:bitcoin"}, {"description": "UNIX timestamp in seconds; defaults to now", "in": "query", "name": "timestamp", "type": "integer", "x-example": 1700000000}, {"description": "Measure the window after the timestamp instead of before it; needs timestamp, otherwise the upstream returns no data", "in": "query", "name": "look_forward", "type": "boolean", "x-example": false}, {"description": "Window between data points", "enum": ["5m", "15m", "30m", "1h", "2h", "4h", "6h", "12h", "1d", "2d", "3d", "1w", "2w", "3w", "2M", "3M", "6M", "12M"], "in": "query", "name": "period", "type": "string"}], "path": "/defillama/coins/percentage", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "coins", "required": true, "type": "string"}, {"in": "query", "name": "timestamp", "type": "integer"}, {"in": "query", "name": "look_forward", "type": "boolean"}, {"enum": ["5m", "15m", "30m", "1h", "2h", "4h", "6h", "12h", "1d", "2d", "3d", "1w", "2w", "3w", "2M", "3M", "6M", "12M"], "in": "query", "name": "period", "type": "string"}], "security": ["ApiKeyAuth"]}, "defillama-coin-prices": {"bodyParam": null, "bodyRequired": false, "id": "defillama-coin-prices", "method": "GET", "params": [{"description": "Comma-separated {chain}:{address} coin list", "in": "query", "name": "coins", "required": true, "type": "string", "x-example": "coingecko:bitcoin,ethereum:0xdF574c24545E5FfEcb9a659c229253D4111d87e1"}], "path": "/defillama/coins/prices", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "coins", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "defillama-coin-prices-batch-history": {"bodyParam": null, "bodyRequired": false, "id": "defillama-coin-prices-batch-history", "method": "GET", "params": [{"description": "JSON object of {chain}:{address} specs to UNIX timestamp arrays", "in": "query", "name": "coins", "required": true, "type": "string", "x-example": "{\"coingecko:ethereum\":[1666869543]}"}], "path": "/defillama/coins/prices/batch", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "coins", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "defillama-coin-prices-first": {"bodyParam": null, "bodyRequired": false, "id": "defillama-coin-prices-first", "method": "GET", "params": [{"description": "Comma-separated {chain}:{address} coin list", "in": "query", "name": "coins", "required": true, "type": "string", "x-example": "coingecko:bitcoin"}], "path": "/defillama/coins/prices/first", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "coins", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "defillama-coin-prices-historical": {"bodyParam": null, "bodyRequired": false, "id": "defillama-coin-prices-historical", "method": "GET", "params": [{"description": "Comma-separated {chain}:{address} coin list", "in": "query", "name": "coins", "required": true, "type": "string", "x-example": "coingecko:bitcoin"}, {"description": "UNIX timestamp in seconds", "in": "query", "name": "timestamp", "required": true, "type": "integer", "x-example": 1648680149}], "path": "/defillama/coins/prices/historical", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "coins", "required": true, "type": "string"}, {"in": "query", "name": "timestamp", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "defillama-dex-summary": {"bodyParam": null, "bodyRequired": false, "id": "defillama-dex-summary", "method": "GET", "params": [{"description": "DefiLlama DEX protocol slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "uniswap"}], "path": "/defillama/summary/dexs/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "defillama-dexs": {"bodyParam": null, "bodyRequired": false, "id": "defillama-dexs", "method": "GET", "params": [{"description": "Chain name to scope the overview; omit for all chains", "in": "query", "name": "chain", "type": "string", "x-example": "Ethereum"}], "path": "/defillama/overview/dexs", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "chain", "type": "string"}], "security": ["ApiKeyAuth"]}, "defillama-fee-summary": {"bodyParam": null, "bodyRequired": false, "id": "defillama-fee-summary", "method": "GET", "params": [{"description": "DefiLlama protocol slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "uniswap"}, {"description": "Fee metric", "enum": ["dailyFees", "dailyRevenue", "dailyHoldersRevenue", "dailyProtocolRevenue", "dailyUserFees", "dailySupplySideRevenue", "dailyBribesRevenue", "dailyTokenTaxes", "dailyAppFees", "dailyAppRevenue"], "in": "query", "name": "data_type", "type": "string"}], "path": "/defillama/summary/fees/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"enum": ["dailyFees", "dailyRevenue", "dailyHoldersRevenue", "dailyProtocolRevenue", "dailyUserFees", "dailySupplySideRevenue", "dailyBribesRevenue", "dailyTokenTaxes", "dailyAppFees", "dailyAppRevenue"], "in": "query", "name": "data_type", "type": "string"}], "security": ["ApiKeyAuth"]}, "defillama-fees": {"bodyParam": null, "bodyRequired": false, "id": "defillama-fees", "method": "GET", "params": [{"description": "Chain name to scope the overview; omit for all chains", "in": "query", "name": "chain", "type": "string", "x-example": "Ethereum"}, {"description": "Fee metric", "enum": ["dailyFees", "dailyRevenue", "dailyHoldersRevenue", "dailyProtocolRevenue", "dailyUserFees", "dailySupplySideRevenue", "dailyBribesRevenue", "dailyTokenTaxes", "dailyAppFees", "dailyAppRevenue"], "in": "query", "name": "data_type", "type": "string"}], "path": "/defillama/overview/fees", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "chain", "type": "string"}, {"enum": ["dailyFees", "dailyRevenue", "dailyHoldersRevenue", "dailyProtocolRevenue", "dailyUserFees", "dailySupplySideRevenue", "dailyBribesRevenue", "dailyTokenTaxes", "dailyAppFees", "dailyAppRevenue"], "in": "query", "name": "data_type", "type": "string"}], "security": ["ApiKeyAuth"]}, "defillama-open-interest": {"bodyParam": null, "bodyRequired": false, "id": "defillama-open-interest", "method": "GET", "params": [{"description": "Chain name to scope the overview; omit for all chains", "in": "query", "name": "chain", "type": "string", "x-example": "Ethereum"}], "path": "/defillama/overview/open-interest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "chain", "type": "string"}], "security": ["ApiKeyAuth"]}, "defillama-options": {"bodyParam": null, "bodyRequired": false, "id": "defillama-options", "method": "GET", "params": [{"description": "Chain name to scope the overview; omit for all chains", "in": "query", "name": "chain", "type": "string", "x-example": "Ethereum"}, {"description": "Options volume metric", "enum": ["dailyNotionalVolume", "dailyPremiumVolume"], "in": "query", "name": "data_type", "type": "string"}], "path": "/defillama/overview/options", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "chain", "type": "string"}, {"enum": ["dailyNotionalVolume", "dailyPremiumVolume"], "in": "query", "name": "data_type", "type": "string"}], "security": ["ApiKeyAuth"]}, "defillama-options-summary": {"bodyParam": null, "bodyRequired": false, "id": "defillama-options-summary", "method": "GET", "params": [{"description": "DefiLlama options venue slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "derive"}, {"description": "Options volume metric", "enum": ["dailyNotionalVolume", "dailyPremiumVolume"], "in": "query", "name": "data_type", "type": "string"}], "path": "/defillama/summary/options/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [{"enum": ["dailyNotionalVolume", "dailyPremiumVolume"], "in": "query", "name": "data_type", "type": "string"}], "security": ["ApiKeyAuth"]}, "defillama-pool-chart": {"bodyParam": null, "bodyRequired": false, "id": "defillama-pool-chart", "method": "GET", "params": [{"description": "Yield pool id from /defillama/yields/pools", "in": "path", "name": "pool_id", "required": true, "type": "string", "x-example": "747c1d2a-c668-4682-b9f9-296708a3dd90"}], "path": "/defillama/yields/pool/{pool_id}", "pathParams": ["pool_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "defillama-protocol": {"bodyParam": null, "bodyRequired": false, "id": "defillama-protocol", "method": "GET", "params": [{"description": "DefiLlama protocol slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "uniswap"}], "path": "/defillama/protocol/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "defillama-protocols": {"bodyParam": null, "bodyRequired": false, "id": "defillama-protocols", "method": "GET", "params": [], "path": "/defillama/protocols", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "defillama-stablecoin": {"bodyParam": null, "bodyRequired": false, "id": "defillama-stablecoin", "method": "GET", "params": [{"description": "DefiLlama stablecoin id from /defillama/stablecoins", "in": "path", "name": "asset", "required": true, "type": "integer", "x-example": 1}, {"description": "Keep one chain in chainBalances and currentChainBalances, case-insensitive; names come from /defillama/stablecoin/chains", "in": "query", "name": "chain", "type": "string", "x-example": "Ethereum"}, {"description": "Keep dated points at or after this UNIX timestamp in seconds", "in": "query", "name": "start", "type": "integer", "x-example": 1767225600}, {"description": "Keep dated points at or before this UNIX timestamp in seconds", "in": "query", "name": "end", "type": "integer", "x-example": 1769904000}, {"default": true, "description": "Set false to drop the bridgedTo breakdown from dated points", "in": "query", "name": "include_bridged", "type": "boolean"}], "path": "/defillama/stablecoin/{asset}", "pathParams": ["asset"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "chain", "type": "string"}, {"in": "query", "name": "start", "type": "integer"}, {"in": "query", "name": "end", "type": "integer"}, {"in": "query", "name": "include_bridged", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "defillama-stablecoin-chains": {"bodyParam": null, "bodyRequired": false, "id": "defillama-stablecoin-chains", "method": "GET", "params": [], "path": "/defillama/stablecoin/chains", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "defillama-stablecoin-charts": {"bodyParam": null, "bodyRequired": false, "id": "defillama-stablecoin-charts", "method": "GET", "params": [{"description": "Chain name, case-insensitive; omit for all chains", "in": "query", "name": "chain", "type": "string", "x-example": "Ethereum"}, {"description": "Stablecoin id from /defillama/stablecoins", "in": "query", "name": "stablecoin", "type": "integer", "x-example": 1}], "path": "/defillama/stablecoin/charts", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "chain", "type": "string"}, {"in": "query", "name": "stablecoin", "type": "integer"}], "security": ["ApiKeyAuth"]}, "defillama-stablecoin-prices": {"bodyParam": null, "bodyRequired": false, "id": "defillama-stablecoin-prices", "method": "GET", "params": [], "path": "/defillama/stablecoin/prices", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "defillama-stablecoins": {"bodyParam": null, "bodyRequired": false, "id": "defillama-stablecoins", "method": "GET", "params": [{"description": "Include current stablecoin prices", "in": "query", "name": "include_prices", "type": "boolean", "x-example": true}], "path": "/defillama/stablecoins", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "include_prices", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "defillama-tvl": {"bodyParam": null, "bodyRequired": false, "id": "defillama-tvl", "method": "GET", "params": [{"description": "DefiLlama protocol slug", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "uniswap"}], "path": "/defillama/tvl/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["defillama-block", "defillama-categories", "defillama-chain-history", "defillama-chain-tvl-history", "defillama-chains", "defillama-coin-chart", "defillama-coin-percentage", "defillama-coin-prices", "defillama-coin-prices-batch-history", "defillama-coin-prices-first", "defillama-coin-prices-historical", "defillama-dex-summary", "defillama-dexs", "defillama-fee-summary", "defillama-fees", "defillama-open-interest", "defillama-options", "defillama-options-summary", "defillama-pool-chart", "defillama-protocol", "defillama-protocols", "defillama-stablecoin", "defillama-stablecoin-chains", "defillama-stablecoin-charts", "defillama-stablecoin-prices", "defillama-stablecoins", "defillama-tvl"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-defillama-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('defillama-categories', params, response_type: response_type)
      end
      define_method('chains') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('defillama-chains', params, response_type: response_type)
      end
      define_method('chain_tvl_history') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('defillama-chain-tvl-history', params, response_type: response_type)
      end
      define_method('chain_history') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('defillama-chain-history', params, response_type: response_type)
      end
      define_method('block') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('defillama-block', params, response_type: response_type)
      end
      define_method('coin_chart') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('defillama-coin-chart', params, response_type: response_type)
      end
      define_method('coin_percentage') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('defillama-coin-percentage', params, response_type: response_type)
      end
      define_method('coin_prices') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('defillama-coin-prices', params, response_type: response_type)
      end
      define_method('coin_prices_batch_history') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('defillama-coin-prices-batch-history', params, response_type: response_type)
      end
      define_method('coin_prices_first') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('defillama-coin-prices-first', params, response_type: response_type)
      end
      define_method('coin_prices_historical') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('defillama-coin-prices-historical', params, response_type: response_type)
      end
      define_method('dexs') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('defillama-dexs', params, response_type: response_type)
      end
      define_method('fees') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('defillama-fees', params, response_type: response_type)
      end
      define_method('open_interest') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('defillama-open-interest', params, response_type: response_type)
      end
      define_method('options') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('defillama-options', params, response_type: response_type)
      end
      define_method('protocol') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('defillama-protocol', params, response_type: response_type)
      end
      define_method('protocols') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('defillama-protocols', params, response_type: response_type)
      end
      define_method('stablecoin_chains') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('defillama-stablecoin-chains', params, response_type: response_type)
      end
      define_method('stablecoin_charts') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('defillama-stablecoin-charts', params, response_type: response_type)
      end
      define_method('stablecoin_prices') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('defillama-stablecoin-prices', params, response_type: response_type)
      end
      define_method('stablecoin') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('defillama-stablecoin', params, response_type: response_type)
      end
      define_method('stablecoins') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('defillama-stablecoins', params, response_type: response_type)
      end
      define_method('dex_summary') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('defillama-dex-summary', params, response_type: response_type)
      end
      define_method('fee_summary') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('defillama-fee-summary', params, response_type: response_type)
      end
      define_method('options_summary') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('defillama-options-summary', params, response_type: response_type)
      end
      define_method('tvl') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('defillama-tvl', params, response_type: response_type)
      end
      define_method('pool_chart') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('defillama-pool-chart', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
