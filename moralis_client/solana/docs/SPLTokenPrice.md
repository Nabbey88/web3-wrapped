# SPLTokenPrice


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**native_price** | [**SPLNativePrice**](SPLNativePrice.md) |  | [optional] 
**usd_price** | **float** |  | [optional] 
**exchange_address** | **str** |  | [optional] 
**exchange_name** | **str** |  | [optional] 

## Example

```python
from moralis_solana.models.spl_token_price import SPLTokenPrice

# TODO update the JSON string below
json = "{}"
# create an instance of SPLTokenPrice from a JSON string
spl_token_price_instance = SPLTokenPrice.from_json(json)
# print the JSON string representation of the object
print(SPLTokenPrice.to_json())

# convert the object into a dict
spl_token_price_dict = spl_token_price_instance.to_dict()
# create an instance of SPLTokenPrice from a dict
spl_token_price_from_dict = SPLTokenPrice.from_dict(spl_token_price_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


