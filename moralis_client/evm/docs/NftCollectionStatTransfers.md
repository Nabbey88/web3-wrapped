# NftCollectionStatTransfers

NFT collection transfer stats

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total** | **str** | The number of transfers of the collection | 

## Example

```python
from moralis_evm.models.nft_collection_stat_transfers import NftCollectionStatTransfers

# TODO update the JSON string below
json = "{}"
# create an instance of NftCollectionStatTransfers from a JSON string
nft_collection_stat_transfers_instance = NftCollectionStatTransfers.from_json(json)
# print the JSON string representation of the object
print(NftCollectionStatTransfers.to_json())

# convert the object into a dict
nft_collection_stat_transfers_dict = nft_collection_stat_transfers_instance.to_dict()
# create an instance of NftCollectionStatTransfers from a dict
nft_collection_stat_transfers_from_dict = NftCollectionStatTransfers.from_dict(nft_collection_stat_transfers_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


