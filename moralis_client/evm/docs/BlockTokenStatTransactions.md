# BlockTokenStatTransactions

Transaction stats

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total** | **str** | The number of transactions made in a block | 

## Example

```python
from moralis_evm.models.block_token_stat_transactions import BlockTokenStatTransactions

# TODO update the JSON string below
json = "{}"
# create an instance of BlockTokenStatTransactions from a JSON string
block_token_stat_transactions_instance = BlockTokenStatTransactions.from_json(json)
# print the JSON string representation of the object
print(BlockTokenStatTransactions.to_json())

# convert the object into a dict
block_token_stat_transactions_dict = block_token_stat_transactions_instance.to_dict()
# create an instance of BlockTokenStatTransactions from a dict
block_token_stat_transactions_from_dict = BlockTokenStatTransactions.from_dict(block_token_stat_transactions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


