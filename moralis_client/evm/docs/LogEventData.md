# LogEventData

The content of the event

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_from** | **str** |  | [optional] [readonly] 
**to** | **str** |  | [optional] [readonly] 
**value** | **str** |  | [optional] [readonly] 

## Example

```python
from moralis_evm.models.log_event_data import LogEventData

# TODO update the JSON string below
json = "{}"
# create an instance of LogEventData from a JSON string
log_event_data_instance = LogEventData.from_json(json)
# print the JSON string representation of the object
print(LogEventData.to_json())

# convert the object into a dict
log_event_data_dict = log_event_data_instance.to_dict()
# create an instance of LogEventData from a dict
log_event_data_from_dict = LogEventData.from_dict(log_event_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


