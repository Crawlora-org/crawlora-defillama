import { DefiLlamaClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new DefiLlamaClient({ apiKey });

  const chains = await client.chains({  });
  console.log("chains", chains);
  const chainHistory = await client.chainHistory({ chain: "Ethereum" });
  console.log("chainHistory", chainHistory);
