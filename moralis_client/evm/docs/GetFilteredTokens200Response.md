# GetFilteredTokens200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**metadata** | [**GetFilteredTokens200ResponseMetadata**](GetFilteredTokens200ResponseMetadata.md) |  | [optional] 
**metrics** | **object** |  | [optional] 

## Example

```python
from moralis_evm.models.get_filtered_tokens200_response import GetFilteredTokens200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetFilteredTokens200Response from a JSON string
get_filtered_tokens200_response_instance = GetFilteredTokens200Response.from_json(json)
# print the JSON string representation of the object
print(GetFilteredTokens200Response.to_json())

# convert the object into a dict
get_filtered_tokens200_response_dict = get_filtered_tokens200_response_instance.to_dict()
# create an instance of GetFilteredTokens200Response from a dict
get_filtered_tokens200_response_from_dict = GetFilteredTokens200Response.from_dict(get_filtered_tokens200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


