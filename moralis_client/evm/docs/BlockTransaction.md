# BlockTransaction


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**hash** | **str** | The hash of the transaction | 
**nonce** | **str** | The nonce | 
**transaction_index** | **str** |  | 
**from_address_entity** | **str** | The from address entity | [optional] 
**from_address_entity_logo** | **str** | The logo of the from address entity | [optional] 
**from_address** | **str** | The from address | 
**from_address_label** | **str** | The label of the from address | [optional] 
**to_address_entity** | **str** | The to address entity | [optional] 
**to_address_entity_logo** | **str** | The logo of the to address entity | [optional] 
**to_address** | **str** | The to address | [optional] 
**to_address_label** | **str** | The label of the to address | [optional] 
**value** | **str** | The value sent | 
**gas** | **str** |  | [optional] 
**gas_price** | **str** | The gas price | 
**input** | **str** |  | 
**receipt_cumulative_gas_used** | **str** |  | 
**receipt_gas_used** | **str** |  | 
**receipt_contract_address** | **str** |  | [optional] 
**receipt_root** | **str** |  | [optional] 
**receipt_status** | **str** |  | 
**block_timestamp** | **str** | The block timestamp | 
**block_number** | **str** | The block number | 
**block_hash** | **str** | The hash of the block | 
**logs** | [**List[Log]**](Log.md) | The logs of the transaction | [optional] 
**internal_transactions** | [**List[InternalTransaction]**](InternalTransaction.md) | The internal transactions of the transaction | [optional] 

## Example

```python
from moralis_evm.models.block_transaction import BlockTransaction

# TODO update the JSON string below
json = "{}"
# create an instance of BlockTransaction from a JSON string
block_transaction_instance = BlockTransaction.from_json(json)
# print the JSON string representation of the object
print(BlockTransaction.to_json())

# convert the object into a dict
block_transaction_dict = block_transaction_instance.to_dict()
# create an instance of BlockTransaction from a dict
block_transaction_from_dict = BlockTransaction.from_dict(block_transaction_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


