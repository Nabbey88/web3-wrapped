# NFTMetadata


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**mint** | **str** |  | 
**standard** | **str** |  | 
**name** | **str** |  | 
**symbol** | **str** |  | 
**metaplex** | [**MetaplexNFT**](MetaplexNFT.md) |  | 

## Example

```python
from moralis_solana.models.nft_metadata import NFTMetadata

# TODO update the JSON string below
json = "{}"
# create an instance of NFTMetadata from a JSON string
nft_metadata_instance = NFTMetadata.from_json(json)
# print the JSON string representation of the object
print(NFTMetadata.to_json())

# convert the object into a dict
nft_metadata_dict = nft_metadata_instance.to_dict()
# create an instance of NFTMetadata from a dict
nft_metadata_from_dict = NFTMetadata.from_dict(nft_metadata_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


