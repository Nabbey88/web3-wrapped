# MarketDataERC20TokenInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**rank** | **int** | The rank | 
**token_name** | **str** | The token name | 
**token_symbol** | **str** | The token symbol | 
**token_logo** | **str** | The token image | 
**token_decimals** | **str** | The token decimals | 
**contract_address** | **str** | The contract address | 
**price_usd** | **str** | The price in USD | 
**price_24h_percent_change** | **str** | The price change in the last 24h | 
**price_7d_percent_change** | **str** | The price change in the last 7d | 
**market_cap_usd** | **str** | The market cap in USD | 

## Example

```python
from moralis_evm.models.market_data_erc20_token_inner import MarketDataERC20TokenInner

# TODO update the JSON string below
json = "{}"
# create an instance of MarketDataERC20TokenInner from a JSON string
market_data_erc20_token_inner_instance = MarketDataERC20TokenInner.from_json(json)
# print the JSON string representation of the object
print(MarketDataERC20TokenInner.to_json())

# convert the object into a dict
market_data_erc20_token_inner_dict = market_data_erc20_token_inner_instance.to_dict()
# create an instance of MarketDataERC20TokenInner from a dict
market_data_erc20_token_inner_from_dict = MarketDataERC20TokenInner.from_dict(market_data_erc20_token_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


