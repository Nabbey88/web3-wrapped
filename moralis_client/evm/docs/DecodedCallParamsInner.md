# DecodedCallParamsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**value** | **str** |  | [optional] 
**type** | **str** |  | [optional] 

## Example

```python
from moralis_evm.models.decoded_call_params_inner import DecodedCallParamsInner

# TODO update the JSON string below
json = "{}"
# create an instance of DecodedCallParamsInner from a JSON string
decoded_call_params_inner_instance = DecodedCallParamsInner.from_json(json)
# print the JSON string representation of the object
print(DecodedCallParamsInner.to_json())

# convert the object into a dict
decoded_call_params_inner_dict = decoded_call_params_inner_instance.to_dict()
# create an instance of DecodedCallParamsInner from a dict
decoded_call_params_inner_from_dict = DecodedCallParamsInner.from_dict(decoded_call_params_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


