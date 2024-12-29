# MarketDataERC20TokensByPriceMovers


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**gainers** | [**List[MarketDataERC20TokenInner]**](MarketDataERC20TokenInner.md) |  | 
**losers** | [**List[MarketDataERC20TokenInner]**](MarketDataERC20TokenInner.md) |  | 

## Example

```python
from moralis_evm.models.market_data_erc20_tokens_by_price_movers import MarketDataERC20TokensByPriceMovers

# TODO update the JSON string below
json = "{}"
# create an instance of MarketDataERC20TokensByPriceMovers from a JSON string
market_data_erc20_tokens_by_price_movers_instance = MarketDataERC20TokensByPriceMovers.from_json(json)
# print the JSON string representation of the object
print(MarketDataERC20TokensByPriceMovers.to_json())

# convert the object into a dict
market_data_erc20_tokens_by_price_movers_dict = market_data_erc20_tokens_by_price_movers_instance.to_dict()
# create an instance of MarketDataERC20TokensByPriceMovers from a dict
market_data_erc20_tokens_by_price_movers_from_dict = MarketDataERC20TokensByPriceMovers.from_dict(market_data_erc20_tokens_by_price_movers_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


