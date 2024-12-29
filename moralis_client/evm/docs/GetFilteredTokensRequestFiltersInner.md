# GetFilteredTokensRequestFiltersInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**metric** | [**TokenExplorerMetrics**](TokenExplorerMetrics.md) |  | 
**time_frame** | [**TokenExplorerTimeFrames**](TokenExplorerTimeFrames.md) |  | 
**gt** | **float** | Greater-than value for the filter | [optional] 
**lt** | **float** | Less-than value for the filter | [optional] 
**eq** | **float** | Equal-to value for the filter | [optional] 

## Example

```python
from moralis_evm.models.get_filtered_tokens_request_filters_inner import GetFilteredTokensRequestFiltersInner

# TODO update the JSON string below
json = "{}"
# create an instance of GetFilteredTokensRequestFiltersInner from a JSON string
get_filtered_tokens_request_filters_inner_instance = GetFilteredTokensRequestFiltersInner.from_json(json)
# print the JSON string representation of the object
print(GetFilteredTokensRequestFiltersInner.to_json())

# convert the object into a dict
get_filtered_tokens_request_filters_inner_dict = get_filtered_tokens_request_filters_inner_instance.to_dict()
# create an instance of GetFilteredTokensRequestFiltersInner from a dict
get_filtered_tokens_request_filters_inner_from_dict = GetFilteredTokensRequestFiltersInner.from_dict(get_filtered_tokens_request_filters_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


