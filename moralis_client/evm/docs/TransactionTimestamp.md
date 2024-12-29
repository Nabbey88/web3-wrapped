# TransactionTimestamp


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**block_number** | **str** | The block number | 
**block_timestamp** | **str** | The block timestamp | 
**transaction_hash** | **str** | The hash of the transaction | [optional] 

## Example

```python
from moralis_evm.models.transaction_timestamp import TransactionTimestamp

# TODO update the JSON string below
json = "{}"
# create an instance of TransactionTimestamp from a JSON string
transaction_timestamp_instance = TransactionTimestamp.from_json(json)
# print the JSON string representation of the object
print(TransactionTimestamp.to_json())

# convert the object into a dict
transaction_timestamp_dict = transaction_timestamp_instance.to_dict()
# create an instance of TransactionTimestamp from a dict
transaction_timestamp_from_dict = TransactionTimestamp.from_dict(transaction_timestamp_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


