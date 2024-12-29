# NftCollectionStatOwners

NFT collection owner stats

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**current** | **str** | The number of current owners of the collection | 

## Example

```python
from moralis_evm.models.nft_collection_stat_owners import NftCollectionStatOwners

# TODO update the JSON string below
json = "{}"
# create an instance of NftCollectionStatOwners from a JSON string
nft_collection_stat_owners_instance = NftCollectionStatOwners.from_json(json)
# print the JSON string representation of the object
print(NftCollectionStatOwners.to_json())

# convert the object into a dict
nft_collection_stat_owners_dict = nft_collection_stat_owners_instance.to_dict()
# create an instance of NftCollectionStatOwners from a dict
nft_collection_stat_owners_from_dict = NftCollectionStatOwners.from_dict(nft_collection_stat_owners_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


