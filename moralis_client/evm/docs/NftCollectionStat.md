# NftCollectionStat


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total_tokens** | **str** | The number of tokens in the collection | 
**owners** | [**NftCollectionStatOwners**](NftCollectionStatOwners.md) |  | 
**transfers** | [**NftCollectionStatTransfers**](NftCollectionStatTransfers.md) |  | 

## Example

```python
from moralis_evm.models.nft_collection_stat import NftCollectionStat

# TODO update the JSON string below
json = "{}"
# create an instance of NftCollectionStat from a JSON string
nft_collection_stat_instance = NftCollectionStat.from_json(json)
# print the JSON string representation of the object
print(NftCollectionStat.to_json())

# convert the object into a dict
nft_collection_stat_dict = nft_collection_stat_instance.to_dict()
# create an instance of NftCollectionStat from a dict
nft_collection_stat_from_dict = NftCollectionStat.from_dict(nft_collection_stat_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


