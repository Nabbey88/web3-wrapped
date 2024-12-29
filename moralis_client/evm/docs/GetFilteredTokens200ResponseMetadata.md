# GetFilteredTokens200ResponseMetadata


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token_address** | **str** |  | [optional] 
**chain_id** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**symbol** | **str** |  | [optional] 
**decimals** | **float** |  | [optional] 
**logo** | **str** |  | [optional] 
**block_number_minted** | **float** |  | [optional] 
**usd_price** | **float** |  | [optional] 
**security** | [**GetFilteredTokens200ResponseMetadataSecurity**](GetFilteredTokens200ResponseMetadataSecurity.md) |  | [optional] 

## Example

```python
from moralis_evm.models.get_filtered_tokens200_response_metadata import GetFilteredTokens200ResponseMetadata

# TODO update the JSON string below
json = "{}"
# create an instance of GetFilteredTokens200ResponseMetadata from a JSON string
get_filtered_tokens200_response_metadata_instance = GetFilteredTokens200ResponseMetadata.from_json(json)
# print the JSON string representation of the object
print(GetFilteredTokens200ResponseMetadata.to_json())

# convert the object into a dict
get_filtered_tokens200_response_metadata_dict = get_filtered_tokens200_response_metadata_instance.to_dict()
# create an instance of GetFilteredTokens200ResponseMetadata from a dict
get_filtered_tokens200_response_metadata_from_dict = GetFilteredTokens200ResponseMetadata.from_dict(get_filtered_tokens200_response_metadata_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


