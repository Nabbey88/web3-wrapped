# GetFilteredTokensRequestSortBy

Metric and time frame to sort by

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**metric** | [**TokenExplorerMetrics**](TokenExplorerMetrics.md) |  | 
**time_frame** | [**TokenExplorerTimeFrames**](TokenExplorerTimeFrames.md) |  | 
**type** | **str** | The order of sorting | 

## Example

```python
from moralis_evm.models.get_filtered_tokens_request_sort_by import GetFilteredTokensRequestSortBy

# TODO update the JSON string below
json = "{}"
# create an instance of GetFilteredTokensRequestSortBy from a JSON string
get_filtered_tokens_request_sort_by_instance = GetFilteredTokensRequestSortBy.from_json(json)
# print the JSON string representation of the object
print(GetFilteredTokensRequestSortBy.to_json())

# convert the object into a dict
get_filtered_tokens_request_sort_by_dict = get_filtered_tokens_request_sort_by_instance.to_dict()
# create an instance of GetFilteredTokensRequestSortBy from a dict
get_filtered_tokens_request_sort_by_from_dict = GetFilteredTokensRequestSortBy.from_dict(get_filtered_tokens_request_sort_by_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


