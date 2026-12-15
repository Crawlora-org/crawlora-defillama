import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class DefiLlamaClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-defillama-js/0.1.0" });
    this["categories"] = (...args) => this.request("defillama-categories", ...args);
    this["chains"] = (...args) => this.request("defillama-chains", ...args);
    this["chainTvlHistory"] = (...args) => this.request("defillama-chain-tvl-history", ...args);
    this["chainHistory"] = (...args) => this.request("defillama-chain-history", ...args);
    this["block"] = (...args) => this.request("defillama-block", ...args);
    this["coinChart"] = (...args) => this.request("defillama-coin-chart", ...args);
    this["coinPercentage"] = (...args) => this.request("defillama-coin-percentage", ...args);
    this["coinPrices"] = (...args) => this.request("defillama-coin-prices", ...args);
    this["coinPricesBatchHistory"] = (...args) => this.request("defillama-coin-prices-batch-history", ...args);
    this["coinPricesFirst"] = (...args) => this.request("defillama-coin-prices-first", ...args);
    this["coinPricesHistorical"] = (...args) => this.request("defillama-coin-prices-historical", ...args);
    this["dexs"] = (...args) => this.request("defillama-dexs", ...args);
    this["fees"] = (...args) => this.request("defillama-fees", ...args);
    this["openInterest"] = (...args) => this.request("defillama-open-interest", ...args);
    this["options"] = (...args) => this.request("defillama-options", ...args);
    this["protocol"] = (...args) => this.request("defillama-protocol", ...args);
    this["protocols"] = (...args) => this.request("defillama-protocols", ...args);
    this["stablecoinChains"] = (...args) => this.request("defillama-stablecoin-chains", ...args);
    this["stablecoinCharts"] = (...args) => this.request("defillama-stablecoin-charts", ...args);
    this["stablecoinPrices"] = (...args) => this.request("defillama-stablecoin-prices", ...args);
    this["stablecoin"] = (...args) => this.request("defillama-stablecoin", ...args);
    this["stablecoins"] = (...args) => this.request("defillama-stablecoins", ...args);
    this["dexSummary"] = (...args) => this.request("defillama-dex-summary", ...args);
    this["feeSummary"] = (...args) => this.request("defillama-fee-summary", ...args);
    this["optionsSummary"] = (...args) => this.request("defillama-options-summary", ...args);
    this["tvl"] = (...args) => this.request("defillama-tvl", ...args);
    this["poolChart"] = (...args) => this.request("defillama-pool-chart", ...args);
  }
}

export { DefiLlamaClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default DefiLlamaClient;
