# NftTokenStatTransfers

NFT token transfer stats

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total** | **str** | The number of transfers of the nft token | 

## Example

```python
from moralis_evm.models.nft_token_stat_transfers import NftTokenStatTransfers

# TODO update the JSON string below
json = "{}"
# create an instance of NftTokenStatTransfers from a JSON string
nft_token_stat_transfers_instance = NftTokenStatTransfers.from_json(json)
# print the JSON string representation of the object
print(NftTokenStatTransfers.to_json())

# convert the object into a dict
nft_token_stat_transfers_dict = nft_token_stat_transfers_instance.to_dict()
# create an instance of NftTokenStatTransfers from a dict
nft_token_stat_transfers_from_dict = NftTokenStatTransfers.from_dict(nft_token_stat_transfers_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


