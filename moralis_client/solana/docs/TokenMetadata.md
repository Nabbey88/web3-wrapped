# TokenMetadata


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**mint** | **str** |  | 
**standard** | **str** |  | 
**name** | **str** |  | 
**symbol** | **str** |  | 
**logo** | **str** |  | 
**decimals** | **str** |  | 
**total_supply** | **str** |  | 
**total_supply_formatted** | **str** |  | 
**metaplex** | [**Metaplex**](Metaplex.md) |  | 

## Example

```python
from moralis_solana.models.token_metadata import TokenMetadata

# TODO update the JSON string below
json = "{}"
# create an instance of TokenMetadata from a JSON string
token_metadata_instance = TokenMetadata.from_json(json)
# print the JSON string representation of the object
print(TokenMetadata.to_json())

# convert the object into a dict
token_metadata_dict = token_metadata_instance.to_dict()
# create an instance of TokenMetadata from a dict
token_metadata_from_dict = TokenMetadata.from_dict(token_metadata_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


