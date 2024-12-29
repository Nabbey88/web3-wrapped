# DecodedEventParamsInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**value** | **str** |  | [optional] 
**type** | **str** |  | [optional] 

## Example

```python
from moralis_evm.models.decoded_event_params_inner import DecodedEventParamsInner

# TODO update the JSON string below
json = "{}"
# create an instance of DecodedEventParamsInner from a JSON string
decoded_event_params_inner_instance = DecodedEventParamsInner.from_json(json)
# print the JSON string representation of the object
print(DecodedEventParamsInner.to_json())

# convert the object into a dict
decoded_event_params_inner_dict = decoded_event_params_inner_instance.to_dict()
# create an instance of DecodedEventParamsInner from a dict
decoded_event_params_inner_from_dict = DecodedEventParamsInner.from_dict(decoded_event_params_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


