# Erc20TokenBalanceWithPriceResult


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**page** | **int** | The current page of the result | [optional] 
**page_size** | **int** | The number of results per page | [optional] 
**cursor** | **str** | The cursor to get to the next page | [optional] 
**result** | [**List[Erc20TokenBalanceWithPrice]**](Erc20TokenBalanceWithPrice.md) |  | 

## Example

```python
from moralis_evm.models.erc20_token_balance_with_price_result import Erc20TokenBalanceWithPriceResult

# TODO update the JSON string below
json = "{}"
# create an instance of Erc20TokenBalanceWithPriceResult from a JSON string
erc20_token_balance_with_price_result_instance = Erc20TokenBalanceWithPriceResult.from_json(json)
# print the JSON string representation of the object
print(Erc20TokenBalanceWithPriceResult.to_json())

# convert the object into a dict
erc20_token_balance_with_price_result_dict = erc20_token_balance_with_price_result_instance.to_dict()
# create an instance of Erc20TokenBalanceWithPriceResult from a dict
erc20_token_balance_with_price_result_from_dict = Erc20TokenBalanceWithPriceResult.from_dict(erc20_token_balance_with_price_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


