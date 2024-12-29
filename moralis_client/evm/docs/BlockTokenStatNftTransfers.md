# BlockTokenStatNftTransfers

NFT transfer stats

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total** | **str** | The number of NFT transfers made in a block | 

## Example

```python
from moralis_evm.models.block_token_stat_nft_transfers import BlockTokenStatNftTransfers

# TODO update the JSON string below
json = "{}"
# create an instance of BlockTokenStatNftTransfers from a JSON string
block_token_stat_nft_transfers_instance = BlockTokenStatNftTransfers.from_json(json)
# print the JSON string representation of the object
print(BlockTokenStatNftTransfers.to_json())

# convert the object into a dict
block_token_stat_nft_transfers_dict = block_token_stat_nft_transfers_instance.to_dict()
# create an instance of BlockTokenStatNftTransfers from a dict
block_token_stat_nft_transfers_from_dict = BlockTokenStatNftTransfers.from_dict(block_token_stat_nft_transfers_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


