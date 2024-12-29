# LogCollection


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**page** | **int** | The current page of the result | [optional] 
**page_size** | **int** | The number of results per page | [optional] 
**cursor** | **str** | The cursor to get to the next page | [optional] 
**result** | [**List[LogEventByAddress]**](LogEventByAddress.md) |  | 

## Example

```python
from moralis_evm.models.log_collection import LogCollection

# TODO update the JSON string below
json = "{}"
# create an instance of LogCollection from a JSON string
log_collection_instance = LogCollection.from_json(json)
# print the JSON string representation of the object
print(LogCollection.to_json())

# convert the object into a dict
log_collection_dict = log_collection_instance.to_dict()
# create an instance of LogCollection from a dict
log_collection_from_dict = LogCollection.from_dict(log_collection_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


