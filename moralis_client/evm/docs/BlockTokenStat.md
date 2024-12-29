# BlockTokenStat


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**transactions** | [**BlockTokenStatTransactions**](BlockTokenStatTransactions.md) |  | 
**nft_transfers** | [**BlockTokenStatNftTransfers**](BlockTokenStatNftTransfers.md) |  | 

## Example

```python
from moralis_evm.models.block_token_stat import BlockTokenStat

# TODO update the JSON string below
json = "{}"
# create an instance of BlockTokenStat from a JSON string
block_token_stat_instance = BlockTokenStat.from_json(json)
# print the JSON string representation of the object
print(BlockTokenStat.to_json())

# convert the object into a dict
block_token_stat_dict = block_token_stat_instance.to_dict()
# create an instance of BlockTokenStat from a dict
block_token_stat_from_dict = BlockTokenStat.from_dict(block_token_stat_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


