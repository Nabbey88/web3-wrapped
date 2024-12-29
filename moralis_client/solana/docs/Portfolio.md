# Portfolio


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**native_balance** | [**NativeBalance**](NativeBalance.md) |  | 
**nfts** | [**List[SPLNFT]**](SPLNFT.md) |  | 
**tokens** | [**List[SPLTokenBalance]**](SPLTokenBalance.md) |  | 

## Example

```python
from moralis_solana.models.portfolio import Portfolio

# TODO update the JSON string below
json = "{}"
# create an instance of Portfolio from a JSON string
portfolio_instance = Portfolio.from_json(json)
# print the JSON string representation of the object
print(Portfolio.to_json())

# convert the object into a dict
portfolio_dict = portfolio_instance.to_dict()
# create an instance of Portfolio from a dict
portfolio_from_dict = Portfolio.from_dict(portfolio_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


