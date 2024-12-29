# Erc721Metadata


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The name of the token contract | 
**symbol** | **str** | The symbol of the NFT contract | 
**token_uri** | **str** |  | [optional] 

## Example

```python
from moralis_evm.models.erc721_metadata import Erc721Metadata

# TODO update the JSON string below
json = "{}"
# create an instance of Erc721Metadata from a JSON string
erc721_metadata_instance = Erc721Metadata.from_json(json)
# print the JSON string representation of the object
print(Erc721Metadata.to_json())

# convert the object into a dict
erc721_metadata_dict = erc721_metadata_instance.to_dict()
# create an instance of Erc721Metadata from a dict
erc721_metadata_from_dict = Erc721Metadata.from_dict(erc721_metadata_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


