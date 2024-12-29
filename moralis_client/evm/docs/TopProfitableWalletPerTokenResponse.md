# TopProfitableWalletPerTokenResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**avg_buy_price_usd** | **str** | Average buy price in USD. | 
**avg_cost_of_quantity_sold** | **str** | Average cost of quantity sold. | 
**avg_sell_price_usd** | **str** | Average sell price in USD. | 
**count_of_trades** | **float** | Total number of trades. | 
**realized_profit_percentage** | **float** | Realized profit as a percentage. | 
**realized_profit_usd** | **str** | Realized profit in USD. | 
**total_sold_usd** | **str** | Total amount in USD for sold tokens. | 
**total_tokens_bought** | **str** | Total number of tokens bought. | 
**total_tokens_sold** | **str** | Total number of tokens sold. | 
**total_usd_invested** | **str** | Total amount of USD invested. | 
**address** | **str** | The wallet address. | 

## Example

```python
from moralis_evm.models.top_profitable_wallet_per_token_response import TopProfitableWalletPerTokenResponse

# TODO update the JSON string below
json = "{}"
# create an instance of TopProfitableWalletPerTokenResponse from a JSON string
top_profitable_wallet_per_token_response_instance = TopProfitableWalletPerTokenResponse.from_json(json)
# print the JSON string representation of the object
print(TopProfitableWalletPerTokenResponse.to_json())

# convert the object into a dict
top_profitable_wallet_per_token_response_dict = top_profitable_wallet_per_token_response_instance.to_dict()
# create an instance of TopProfitableWalletPerTokenResponse from a dict
top_profitable_wallet_per_token_response_from_dict = TopProfitableWalletPerTokenResponse.from_dict(top_profitable_wallet_per_token_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


