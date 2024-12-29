# InternalTransaction


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**transaction_hash** | **str** | The hash of the transaction | 
**block_number** | **str** | The block number | 
**block_hash** | **str** | The block hash | 
**type** | **str** | Call type | 
**var_from** | **str** | The sender | 
**to** | **str** | The recipient | 
**value** | **str** | The value that was transfered (in wei) | 
**gas** | **str** | The gas of the transaction | 
**gas_used** | **str** | The used gas | 
**input** | **str** | The input | 
**output** | **str** | The output | 

## Example

```python
from moralis_evm.models.internal_transaction import InternalTransaction

# TODO update the JSON string below
json = "{}"
# create an instance of InternalTransaction from a JSON string
internal_transaction_instance = InternalTransaction.from_json(json)
# print the JSON string representation of the object
print(InternalTransaction.to_json())

# convert the object into a dict
internal_transaction_dict = internal_transaction_instance.to_dict()
# create an instance of InternalTransaction from a dict
internal_transaction_from_dict = InternalTransaction.from_dict(internal_transaction_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


