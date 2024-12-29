# Erc20Transaction


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token_name** | **str** |  | 
**token_symbol** | **str** |  | 
**token_logo** | **str** |  | [optional] 
**token_decimals** | **str** |  | 
**transaction_hash** | **str** | The transaction hash | 
**address** | **str** | The address of the token | 
**block_timestamp** | **str** | The block timestamp | 
**block_number** | **str** | The block number | 
**block_hash** | **str** | The block hash | 
**to_address_entity** | **str** | The to address entity | [optional] 
**to_address_entity_logo** | **str** | The logo of the to address entity | [optional] 
**to_address** | **str** | The recipient | [optional] 
**to_address_label** | **str** | The label of the to address | [optional] 
**from_address_entity** | **str** | The from address entity | [optional] 
**from_address_entity_logo** | **str** | The logo of the from address entity | [optional] 
**from_address** | **str** | The sender | 
**from_address_label** | **str** | The label of the from address | [optional] 
**value** | **str** | The value that was transfered (in wei) | 
**transaction_index** | **int** | The transaction index of the transfer within the block | 
**log_index** | **int** | The log index of the transfer within the block | 
**possible_spam** | **bool** | Indicates if a contract is possibly a spam contract | 
**verified_contract** | **bool** | Indicates if a contract is verified | 

## Example

```python
from moralis_evm.models.erc20_transaction import Erc20Transaction

# TODO update the JSON string below
json = "{}"
# create an instance of Erc20Transaction from a JSON string
erc20_transaction_instance = Erc20Transaction.from_json(json)
# print the JSON string representation of the object
print(Erc20Transaction.to_json())

# convert the object into a dict
erc20_transaction_dict = erc20_transaction_instance.to_dict()
# create an instance of Erc20Transaction from a dict
erc20_transaction_from_dict = Erc20Transaction.from_dict(erc20_transaction_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


