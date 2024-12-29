# SniperTransaction


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**transaction_hash** | **str** |  | 
**transaction_timestamp** | **str** |  | 
**blocks_after_creation** | **float** |  | 

## Example

```python
from moralis_solana.models.sniper_transaction import SniperTransaction

# TODO update the JSON string below
json = "{}"
# create an instance of SniperTransaction from a JSON string
sniper_transaction_instance = SniperTransaction.from_json(json)
# print the JSON string representation of the object
print(SniperTransaction.to_json())

# convert the object into a dict
sniper_transaction_dict = sniper_transaction_instance.to_dict()
# create an instance of SniperTransaction from a dict
sniper_transaction_from_dict = SniperTransaction.from_dict(sniper_transaction_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


