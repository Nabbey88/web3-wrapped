# GetMultipleNftsDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tokens** | [**List[TokenItem]**](TokenItem.md) | The tokens to be fetched (max 25 tokens) | 
**normalize_metadata** | **bool** | Should normalized metadata be returned? | [optional] 
**media_items** | **bool** | Should preview media data be returned? | [optional] 

## Example

```python
from moralis_evm.models.get_multiple_nfts_dto import GetMultipleNftsDto

# TODO update the JSON string below
json = "{}"
# create an instance of GetMultipleNftsDto from a JSON string
get_multiple_nfts_dto_instance = GetMultipleNftsDto.from_json(json)
# print the JSON string representation of the object
print(GetMultipleNftsDto.to_json())

# convert the object into a dict
get_multiple_nfts_dto_dict = get_multiple_nfts_dto_instance.to_dict()
# create an instance of GetMultipleNftsDto from a dict
get_multiple_nfts_dto_from_dict = GetMultipleNftsDto.from_dict(get_multiple_nfts_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


