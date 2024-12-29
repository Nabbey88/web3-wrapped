# SwapTokenMetadataDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**address** | **str** |  | 
**name** | **str** |  | 
**symbol** | **str** |  | 
**logo** | **str** |  | 
**amount** | **str** |  | 
**usd_price** | **float** |  | 
**usd_amount** | **float** |  | 
**token_type** | **str** |  | 

## Example

```python
from moralis_solana.models.swap_token_metadata_dto import SwapTokenMetadataDto

# TODO update the JSON string below
json = "{}"
# create an instance of SwapTokenMetadataDto from a JSON string
swap_token_metadata_dto_instance = SwapTokenMetadataDto.from_json(json)
# print the JSON string representation of the object
print(SwapTokenMetadataDto.to_json())

# convert the object into a dict
swap_token_metadata_dto_dict = swap_token_metadata_dto_instance.to_dict()
# create an instance of SwapTokenMetadataDto from a dict
swap_token_metadata_dto_from_dict = SwapTokenMetadataDto.from_dict(swap_token_metadata_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


