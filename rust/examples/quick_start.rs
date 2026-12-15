use crawlora_defillama::{Client, DefillamaChainsParams, ModelDefillamaDefiLlamaResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client.defillama.chains(Default::default()).await?;
    let data: ModelDefillamaDefiLlamaResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
