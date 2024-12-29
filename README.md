# Web3 Wrapped

Analyze Ethereum wallet behavior and determine user personas.

## Setup

1. Clone the repository

2. Install dependencies with Poetry:
````bash
poetry install
````

3. **CRUCIAL STEP**: Install the generated Moralis client:
````bash
cd moralis_client/evm
poetry install
cd ../..
````

This step is necessary because:
- The Moralis client is auto-generated from OpenAPI/Swagger specs
- It needs to be installed as a package to resolve imports correctly
- Modifying the generated code is not recommended

4. Create `.env` file:
````bash
MORALIS_API_KEY=your_api_key_here
LOG_LEVEL=INFO  # Optional, defaults to INFO
````

## Project Structure

````
.
├── moralis_client/          # Generated Moralis API clients
│   ├── __init__.py         # Re-exports needed classes
│   ├── evm/                # EVM API client (auto-generated)
│   └── solana/             # Solana API client (unused)
├── wallet_analyzer.py      # Main analysis logic
├── personas.py            # Persona definitions
└── main.py               # CLI entrypoint
````

## Usage

````bash
poetry run python main.py
````

## Development

- Generated code in `moralis_client/evm/` should not be modified
- Use `moralis_client/__init__.py` to re-export needed classes
- Add new functionality by extending `WalletAnalyzer` class
- Add new personas in `personas.py`

## Regenerating the Client

If you need to update the Moralis client:

1. Update the swagger spec:
````bash
cp new_spec.json moralis_evm_swagger.json
````

2. Regenerate the client:
````bash
openapi-generator-cli generate \
  -i moralis_evm_swagger.json \
  -g python \
  -o ./moralis_client/evm \
  --package-name moralis_evm
````

3. Reinstall the package:
````bash
cd moralis_client/evm
poetry install
cd ../..
````
