# DecodedCall


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**signature** | **str** |  | [optional] 
**label** | **str** |  | [optional] 
**type** | **str** |  | [optional] 
**params** | [**List[DecodedCallParamsInner]**](DecodedCallParamsInner.md) |  | [optional] 

## Example

```python
from moralis_evm.models.decoded_call import DecodedCall

# TODO update the JSON string below
json = "{}"
# create an instance of DecodedCall from a JSON string
decoded_call_instance = DecodedCall.from_json(json)
# print the JSON string representation of the object
print(DecodedCall.to_json())

# convert the object into a dict
decoded_call_dict = decoded_call_instance.to_dict()
# create an instance of DecodedCall from a dict
decoded_call_from_dict = DecodedCall.from_dict(decoded_call_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


