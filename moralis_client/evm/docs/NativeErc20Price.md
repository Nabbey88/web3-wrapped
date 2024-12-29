# NativeErc20Price


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**value** | **str** | The native price of the token | 
**decimals** | **int** | The number of decimals on the token | 
**name** | **str** | The name of the token | 
**symbol** | **str** | The symbol of the token | 
**address** | **str** | The address of the native token | 

## Example

```python
from moralis_evm.models.native_erc20_price import NativeErc20Price

# TODO update the JSON string below
json = "{}"
# create an instance of NativeErc20Price from a JSON string
native_erc20_price_instance = NativeErc20Price.from_json(json)
# print the JSON string representation of the object
print(NativeErc20Price.to_json())

# convert the object into a dict
native_erc20_price_dict = native_erc20_price_instance.to_dict()
# create an instance of NativeErc20Price from a dict
native_erc20_price_from_dict = NativeErc20Price.from_dict(native_erc20_price_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


