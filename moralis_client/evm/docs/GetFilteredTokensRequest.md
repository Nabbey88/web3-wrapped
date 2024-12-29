# GetFilteredTokensRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**chain** | **str** | The blockchain identifier | 
**filters** | [**List[GetFilteredTokensRequestFiltersInner]**](GetFilteredTokensRequestFiltersInner.md) | List of filters to apply | 
**sort_by** | [**GetFilteredTokensRequestSortBy**](GetFilteredTokensRequestSortBy.md) |  | 
**time_frames_to_return** | [**List[TokenExplorerTimeFrames]**](TokenExplorerTimeFrames.md) | List of time frames to return in the response | [optional] 
**metrics_to_return** | [**List[TokenExplorerMetrics]**](TokenExplorerMetrics.md) | List of metrics to return in the response | [optional] 
**limit** | **float** | Maximum number of results | 

## Example

```python
from moralis_evm.models.get_filtered_tokens_request import GetFilteredTokensRequest

# TODO update the JSON string below
json = "{}"
# create an instance of GetFilteredTokensRequest from a JSON string
get_filtered_tokens_request_instance = GetFilteredTokensRequest.from_json(json)
# print the JSON string representation of the object
print(GetFilteredTokensRequest.to_json())

# convert the object into a dict
get_filtered_tokens_request_dict = get_filtered_tokens_request_instance.to_dict()
# create an instance of GetFilteredTokensRequest from a dict
get_filtered_tokens_request_from_dict = GetFilteredTokensRequest.from_dict(get_filtered_tokens_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


