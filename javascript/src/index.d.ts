import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class DefiLlamaClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categories(params?: OperationParamsMap["defillama-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  chains(params?: OperationParamsMap["defillama-chains"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  chainTvlHistory(params?: OperationParamsMap["defillama-chain-tvl-history"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  chainHistory(params: OperationParamsMap["defillama-chain-history"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  block(params: OperationParamsMap["defillama-block"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  coinChart(params: OperationParamsMap["defillama-coin-chart"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  coinPercentage(params: OperationParamsMap["defillama-coin-percentage"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  coinPrices(params: OperationParamsMap["defillama-coin-prices"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  coinPricesBatchHistory(params: OperationParamsMap["defillama-coin-prices-batch-history"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  coinPricesFirst(params: OperationParamsMap["defillama-coin-prices-first"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  coinPricesHistorical(params: OperationParamsMap["defillama-coin-prices-historical"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  dexs(params?: OperationParamsMap["defillama-dexs"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  fees(params?: OperationParamsMap["defillama-fees"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  openInterest(params?: OperationParamsMap["defillama-open-interest"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  options(params?: OperationParamsMap["defillama-options"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  protocol(params: OperationParamsMap["defillama-protocol"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  protocols(params?: OperationParamsMap["defillama-protocols"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  stablecoinChains(params?: OperationParamsMap["defillama-stablecoin-chains"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  stablecoinCharts(params?: OperationParamsMap["defillama-stablecoin-charts"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  stablecoinPrices(params?: OperationParamsMap["defillama-stablecoin-prices"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  stablecoin(params: OperationParamsMap["defillama-stablecoin"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  stablecoins(params?: OperationParamsMap["defillama-stablecoins"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  dexSummary(params: OperationParamsMap["defillama-dex-summary"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  feeSummary(params: OperationParamsMap["defillama-fee-summary"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  optionsSummary(params: OperationParamsMap["defillama-options-summary"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tvl(params: OperationParamsMap["defillama-tvl"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  poolChart(params: OperationParamsMap["defillama-pool-chart"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categories(params?: OperationParamsMap["defillama-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  chains(params?: OperationParamsMap["defillama-chains"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  chainTvlHistory(params?: OperationParamsMap["defillama-chain-tvl-history"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  chainHistory(params: OperationParamsMap["defillama-chain-history"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  block(params: OperationParamsMap["defillama-block"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  coinChart(params: OperationParamsMap["defillama-coin-chart"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  coinPercentage(params: OperationParamsMap["defillama-coin-percentage"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  coinPrices(params: OperationParamsMap["defillama-coin-prices"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  coinPricesBatchHistory(params: OperationParamsMap["defillama-coin-prices-batch-history"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  coinPricesFirst(params: OperationParamsMap["defillama-coin-prices-first"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  coinPricesHistorical(params: OperationParamsMap["defillama-coin-prices-historical"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  dexs(params?: OperationParamsMap["defillama-dexs"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  fees(params?: OperationParamsMap["defillama-fees"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  openInterest(params?: OperationParamsMap["defillama-open-interest"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  options(params?: OperationParamsMap["defillama-options"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  protocol(params: OperationParamsMap["defillama-protocol"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  protocols(params?: OperationParamsMap["defillama-protocols"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  stablecoinChains(params?: OperationParamsMap["defillama-stablecoin-chains"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  stablecoinCharts(params?: OperationParamsMap["defillama-stablecoin-charts"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  stablecoinPrices(params?: OperationParamsMap["defillama-stablecoin-prices"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  stablecoin(params: OperationParamsMap["defillama-stablecoin"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  stablecoins(params?: OperationParamsMap["defillama-stablecoins"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  dexSummary(params: OperationParamsMap["defillama-dex-summary"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  feeSummary(params: OperationParamsMap["defillama-fee-summary"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  optionsSummary(params: OperationParamsMap["defillama-options-summary"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tvl(params: OperationParamsMap["defillama-tvl"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  poolChart(params: OperationParamsMap["defillama-pool-chart"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  categories(...args: OperationRequestArgs<"defillama-categories">): Promise<OperationResponseMap["defillama-categories"]>;
  chains(...args: OperationRequestArgs<"defillama-chains">): Promise<OperationResponseMap["defillama-chains"]>;
  chainTvlHistory(...args: OperationRequestArgs<"defillama-chain-tvl-history">): Promise<OperationResponseMap["defillama-chain-tvl-history"]>;
  chainHistory(...args: OperationRequestArgs<"defillama-chain-history">): Promise<OperationResponseMap["defillama-chain-history"]>;
  block(...args: OperationRequestArgs<"defillama-block">): Promise<OperationResponseMap["defillama-block"]>;
  coinChart(...args: OperationRequestArgs<"defillama-coin-chart">): Promise<OperationResponseMap["defillama-coin-chart"]>;
  coinPercentage(...args: OperationRequestArgs<"defillama-coin-percentage">): Promise<OperationResponseMap["defillama-coin-percentage"]>;
  coinPrices(...args: OperationRequestArgs<"defillama-coin-prices">): Promise<OperationResponseMap["defillama-coin-prices"]>;
  coinPricesBatchHistory(...args: OperationRequestArgs<"defillama-coin-prices-batch-history">): Promise<OperationResponseMap["defillama-coin-prices-batch-history"]>;
  coinPricesFirst(...args: OperationRequestArgs<"defillama-coin-prices-first">): Promise<OperationResponseMap["defillama-coin-prices-first"]>;
  coinPricesHistorical(...args: OperationRequestArgs<"defillama-coin-prices-historical">): Promise<OperationResponseMap["defillama-coin-prices-historical"]>;
  dexs(...args: OperationRequestArgs<"defillama-dexs">): Promise<OperationResponseMap["defillama-dexs"]>;
  fees(...args: OperationRequestArgs<"defillama-fees">): Promise<OperationResponseMap["defillama-fees"]>;
  openInterest(...args: OperationRequestArgs<"defillama-open-interest">): Promise<OperationResponseMap["defillama-open-interest"]>;
  options(...args: OperationRequestArgs<"defillama-options">): Promise<OperationResponseMap["defillama-options"]>;
  protocol(...args: OperationRequestArgs<"defillama-protocol">): Promise<OperationResponseMap["defillama-protocol"]>;
  protocols(...args: OperationRequestArgs<"defillama-protocols">): Promise<OperationResponseMap["defillama-protocols"]>;
  stablecoinChains(...args: OperationRequestArgs<"defillama-stablecoin-chains">): Promise<OperationResponseMap["defillama-stablecoin-chains"]>;
  stablecoinCharts(...args: OperationRequestArgs<"defillama-stablecoin-charts">): Promise<OperationResponseMap["defillama-stablecoin-charts"]>;
  stablecoinPrices(...args: OperationRequestArgs<"defillama-stablecoin-prices">): Promise<OperationResponseMap["defillama-stablecoin-prices"]>;
  stablecoin(...args: OperationRequestArgs<"defillama-stablecoin">): Promise<OperationResponseMap["defillama-stablecoin"]>;
  stablecoins(...args: OperationRequestArgs<"defillama-stablecoins">): Promise<OperationResponseMap["defillama-stablecoins"]>;
  dexSummary(...args: OperationRequestArgs<"defillama-dex-summary">): Promise<OperationResponseMap["defillama-dex-summary"]>;
  feeSummary(...args: OperationRequestArgs<"defillama-fee-summary">): Promise<OperationResponseMap["defillama-fee-summary"]>;
  optionsSummary(...args: OperationRequestArgs<"defillama-options-summary">): Promise<OperationResponseMap["defillama-options-summary"]>;
  tvl(...args: OperationRequestArgs<"defillama-tvl">): Promise<OperationResponseMap["defillama-tvl"]>;
  poolChart(...args: OperationRequestArgs<"defillama-pool-chart">): Promise<OperationResponseMap["defillama-pool-chart"]>;
}
export { DefiLlamaClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default DefiLlamaClient;
