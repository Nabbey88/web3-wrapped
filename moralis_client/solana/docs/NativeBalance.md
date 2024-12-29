# NativeBalance


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**solana** | **str** |  | 
**lamports** | **str** |  | 

## Example

```python
from moralis_solana.models.native_balance import NativeBalance

# TODO update the JSON string below
json = "{}"
# create an instance of NativeBalance from a JSON string
native_balance_instance = NativeBalance.from_json(json)
# print the JSON string representation of the object
print(NativeBalance.to_json())

# convert the object into a dict
native_balance_dict = native_balance_instance.to_dict()
# create an instance of NativeBalance from a dict
native_balance_from_dict = NativeBalance.from_dict(native_balance_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


