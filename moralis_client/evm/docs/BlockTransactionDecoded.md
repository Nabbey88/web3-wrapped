# BlockTransactionDecoded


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
**transaction_fee** | **str** |  | 
**block_timestamp** | **str** | The block timestamp | 
**block_number** | **str** | The block number | 
**block_hash** | **str** | The hash of the block | 
**logs** | [**List[LogVerbose]**](LogVerbose.md) | The logs of the transaction | 
**decoded_call** | [**DecodedCall**](.md) |  | 

## Example

```python
from moralis_evm.models.block_transaction_decoded import BlockTransactionDecoded

# TODO update the JSON string below
json = "{}"
# create an instance of BlockTransactionDecoded from a JSON string
block_transaction_decoded_instance = BlockTransactionDecoded.from_json(json)
# print the JSON string representation of the object
print(BlockTransactionDecoded.to_json())

# convert the object into a dict
block_transaction_decoded_dict = block_transaction_decoded_instance.to_dict()
# create an instance of BlockTransactionDecoded from a dict
block_transaction_decoded_from_dict = BlockTransactionDecoded.from_dict(block_transaction_decoded_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


