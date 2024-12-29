# WalletTokenProfitabilityResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**avg_buy_price_usd** | **str** | Average buy price in USD. | 
**avg_cost_of_quantity_sold** | **str** | Average cost of the quantity sold. | 
**avg_sell_price_usd** | **str** | Average sell price in USD. | 
**count_of_trades** | **str** | Total number of trades. | 
**realized_profit_percentage** | **str** | Realized profit as a percentage. | 
**realized_profit_usd** | **str** | Realized profit in USD. | 
**total_sold_usd** | **str** | Total amount in USD for sold tokens. | 
**total_tokens_bought** | **str** | Total number of tokens bought. | 
**total_tokens_sold** | **str** | Total number of tokens sold. | 
**total_usd_invested** | **str** | Total amount of USD invested. | 

## Example

```python
from moralis_evm.models.wallet_token_profitability_response import WalletTokenProfitabilityResponse

# TODO update the JSON string below
json = "{}"
# create an instance of WalletTokenProfitabilityResponse from a JSON string
wallet_token_profitability_response_instance = WalletTokenProfitabilityResponse.from_json(json)
# print the JSON string representation of the object
print(WalletTokenProfitabilityResponse.to_json())

# convert the object into a dict
wallet_token_profitability_response_dict = wallet_token_profitability_response_instance.to_dict()
# create an instance of WalletTokenProfitabilityResponse from a dict
wallet_token_profitability_response_from_dict = WalletTokenProfitabilityResponse.from_dict(wallet_token_profitability_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


