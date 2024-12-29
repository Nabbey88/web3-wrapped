# WalletProfitabilityTokenData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token_address** | **str** | The address of the traded token. | 
**avg_buy_price_usd** | **str** | Average buy price in USD. | 
**avg_sell_price_usd** | **str** | Average sell price in USD. | 
**total_usd_invested** | **str** | Total USD invested. | 
**total_tokens_sold** | **str** | Total tokens sold. | 
**total_tokens_bought** | **str** | Total tokens bought. | 
**total_sold_usd** | **str** | Total USD received from selling tokens. | 
**avg_cost_of_quantity_sold** | **str** | Average cost of sold quantity. | 
**count_of_trades** | **float** | Count of trades for the token. | 
**realized_profit_usd** | **str** | Realized profit in USD for the token. | 
**realized_profit_percentage** | **float** | Realized profit percentage for the token. | 
**total_buys** | **float** | Total number of buys. | 
**total_sells** | **float** | Total number of sells. | 
**name** | **str** | Name of the token. | 
**symbol** | **str** | Symbol of the token. | 
**decimals** | **str** | Decimals of the token. | 
**logo** | **str** | Logo URL of the token. | 
**possible_spam** | **bool** | Indicates whether the token is possibly spam. | 

## Example

```python
from moralis_evm.models.wallet_profitability_token_data import WalletProfitabilityTokenData

# TODO update the JSON string below
json = "{}"
# create an instance of WalletProfitabilityTokenData from a JSON string
wallet_profitability_token_data_instance = WalletProfitabilityTokenData.from_json(json)
# print the JSON string representation of the object
print(WalletProfitabilityTokenData.to_json())

# convert the object into a dict
wallet_profitability_token_data_dict = wallet_profitability_token_data_instance.to_dict()
# create an instance of WalletProfitabilityTokenData from a dict
wallet_profitability_token_data_from_dict = WalletProfitabilityTokenData.from_dict(wallet_profitability_token_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


