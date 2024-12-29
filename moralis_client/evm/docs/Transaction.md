# Transaction


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**hash** | **str** | The hash of the transaction | 
**nonce** | **str** | The nonce of the transaction | 
**transaction_index** | **str** | The transaction index | 
**from_address_entity** | **str** | The from address entity | [optional] 
**from_address_entity_logo** | **str** | The logo of the from address entity | [optional] 
**from_address** | **str** | The sender | 
**from_address_label** | **str** | The label of the from address | [optional] 
**to_address_entity** | **str** | The to address entity | [optional] 
**to_address_entity_logo** | **str** | The logo of the to address entity | [optional] 
**to_address** | **str** | The recipient | [optional] 
**to_address_label** | **str** | The label of the to address | [optional] 
**value** | **str** | The value that was transferred (in wei) | 
**gas** | **str** | The gas of the transaction | 
**gas_price** | **str** | The gas price | 
**input** | **str** | The input | 
**receipt_cumulative_gas_used** | **str** | The receipt cumulative gas used | 
**receipt_gas_used** | **str** | The receipt gas used | 
**receipt_contract_address** | **str** | The receipt contract address | 
**receipt_root** | **str** | The receipt root | 
**receipt_status** | **str** | The receipt status | 
**transaction_fee** | **str** | The transaction fee | [optional] 
**block_timestamp** | **str** | The block timestamp | 
**block_number** | **str** | The block number | 
**block_hash** | **str** | The block hash | 
**internal_transactions** | [**List[InternalTransaction]**](InternalTransaction.md) | The internal transaction | [optional] 

## Example

```python
from moralis_evm.models.transaction import Transaction

# TODO update the JSON string below
json = "{}"
# create an instance of Transaction from a JSON string
transaction_instance = Transaction.from_json(json)
# print the JSON string representation of the object
print(Transaction.to_json())

# convert the object into a dict
transaction_dict = transaction_instance.to_dict()
# create an instance of Transaction from a dict
transaction_from_dict = Transaction.from_dict(transaction_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


