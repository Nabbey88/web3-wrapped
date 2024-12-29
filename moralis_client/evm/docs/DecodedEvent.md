# DecodedEvent


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**signature** | **str** |  | [optional] 
**label** | **str** |  | [optional] 
**type** | **str** |  | [optional] 
**params** | [**List[DecodedEventParamsInner]**](DecodedEventParamsInner.md) |  | [optional] 

## Example

```python
from moralis_evm.models.decoded_event import DecodedEvent

# TODO update the JSON string below
json = "{}"
# create an instance of DecodedEvent from a JSON string
decoded_event_instance = DecodedEvent.from_json(json)
# print the JSON string representation of the object
print(DecodedEvent.to_json())

# convert the object into a dict
decoded_event_dict = decoded_event_instance.to_dict()
# create an instance of DecodedEvent from a dict
decoded_event_from_dict = DecodedEvent.from_dict(decoded_event_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


