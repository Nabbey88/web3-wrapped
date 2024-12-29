# SearchTokens200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total** | **int** |  | [optional] 
**result** | [**List[SearchTokens200ResponseResultInner]**](SearchTokens200ResponseResultInner.md) |  | [optional] 

## Example

```python
from moralis_evm.models.search_tokens200_response import SearchTokens200Response

# TODO update the JSON string below
json = "{}"
# create an instance of SearchTokens200Response from a JSON string
search_tokens200_response_instance = SearchTokens200Response.from_json(json)
# print the JSON string representation of the object
print(SearchTokens200Response.to_json())

# convert the object into a dict
search_tokens200_response_dict = search_tokens200_response_instance.to_dict()
# create an instance of SearchTokens200Response from a dict
search_tokens200_response_from_dict = SearchTokens200Response.from_dict(search_tokens200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


