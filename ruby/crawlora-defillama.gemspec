require_relative "lib/crawlora/defillama/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-defillama"
  spec.version = Crawlora::Defillama::VERSION
  spec.summary = "DefiLlama API client for Crawlora (27 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted DefiLlama API. Access chain and protocol TVL, fees, decentralized exchanges, stablecoins, token prices, and yield pools. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=defillama-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-defillama", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-defillama/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
