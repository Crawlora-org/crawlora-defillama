import os

from crawlora_defillama import DefiLlamaClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with DefiLlamaClient(api_key=api_key) as client:
    chains = client.chains()
    print('chains', chains)
    chain_history = client.chain_history(chain='Ethereum')
    print('chain_history', chain_history)
