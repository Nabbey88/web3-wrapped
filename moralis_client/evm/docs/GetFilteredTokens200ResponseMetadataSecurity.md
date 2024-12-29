# GetFilteredTokens200ResponseMetadataSecurity


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**is_open_source** | **bool** |  | [optional] 
**is_proxy** | **bool** |  | [optional] 
**is_mintable** | **bool** |  | [optional] 
**hidden_owner** | **bool** |  | [optional] 
**buy_tax** | **str** |  | [optional] 
**sell_tax** | **str** |  | [optional] 
**cannot_buy** | **bool** |  | [optional] 
**cannot_sell_all** | **bool** |  | [optional] 
**is_honey_pot** | **bool** |  | [optional] 

## Example

```python
from moralis_evm.models.get_filtered_tokens200_response_metadata_security import GetFilteredTokens200ResponseMetadataSecurity

# TODO update the JSON string below
json = "{}"
# create an instance of GetFilteredTokens200ResponseMetadataSecurity from a JSON string
get_filtered_tokens200_response_metadata_security_instance = GetFilteredTokens200ResponseMetadataSecurity.from_json(json)
# print the JSON string representation of the object
print(GetFilteredTokens200ResponseMetadataSecurity.to_json())

# convert the object into a dict
get_filtered_tokens200_response_metadata_security_dict = get_filtered_tokens200_response_metadata_security_instance.to_dict()
# create an instance of GetFilteredTokens200ResponseMetadataSecurity from a dict
get_filtered_tokens200_response_metadata_security_from_dict = GetFilteredTokens200ResponseMetadataSecurity.from_dict(get_filtered_tokens200_response_metadata_security_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


