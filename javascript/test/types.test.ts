import { DefiLlamaClient } from "../src/index.js";

const client = new DefiLlamaClient({ apiKey: "test-key" });
void client.chainHistory({"chain": "sample"});
void client.request("defillama-chain-history", {"chain": "sample"});
const streamResponse: Promise<Response> = client.request("defillama-chain-history", {"chain": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("defillama-chain-history", {"chain": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.chainHistory({"chain": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("defillama-chain-history", {"chain": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("defillama-chain-history", {"chain": "sample"}, { responseType: "text" });
void rawText;


void client.categories();
void client.request("defillama-categories");
// @ts-expect-error The selected operation requires its documented params.
void client.chainHistory();
