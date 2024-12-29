# SPLNativePrice


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**value** | **str** |  | 
**decimals** | **float** |  | 
**name** | **str** |  | 
**symbol** | **str** |  | 

## Example

```python
from moralis_solana.models.spl_native_price import SPLNativePrice

# TODO update the JSON string below
json = "{}"
# create an instance of SPLNativePrice from a JSON string
spl_native_price_instance = SPLNativePrice.from_json(json)
# print the JSON string representation of the object
print(SPLNativePrice.to_json())

# convert the object into a dict
spl_native_price_dict = spl_native_price_instance.to_dict()
# create an instance of SPLNativePrice from a dict
spl_native_price_from_dict = SPLNativePrice.from_dict(spl_native_price_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


