# TokenHolderTimelineResult


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**page** | **int** | The current page of the result | [optional] 
**page_size** | **int** | The number of results per page | [optional] 
**cursor** | **str** | The cursor to get to the next page | [optional] 
**result** | [**List[TokenHolderTimelineArray]**](TokenHolderTimelineArray.md) |  | 

## Example

```python
from moralis_evm.models.token_holder_timeline_result import TokenHolderTimelineResult

# TODO update the JSON string below
json = "{}"
# create an instance of TokenHolderTimelineResult from a JSON string
token_holder_timeline_result_instance = TokenHolderTimelineResult.from_json(json)
# print the JSON string representation of the object
print(TokenHolderTimelineResult.to_json())

# convert the object into a dict
token_holder_timeline_result_dict = token_holder_timeline_result_instance.to_dict()
# create an instance of TokenHolderTimelineResult from a dict
token_holder_timeline_result_from_dict = TokenHolderTimelineResult.from_dict(token_holder_timeline_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


