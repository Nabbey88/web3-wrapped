# NativeTransfer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**from_address_entity** | **str** | The from address entity | [optional] 
**from_address_entity_logo** | **str** | The logo of the from address entity | [optional] 
**from_address** | **str** | The address that sent the NFT | 
**from_address_label** | **str** | The label of the from address | [optional] 
**to_address_entity** | **str** | The to address entity | [optional] 
**to_address_entity_logo** | **str** | The logo of the to address entity | [optional] 
**to_address** | **str** | The address that received the NFT | [optional] 
**to_address_label** | **str** | The label of the to address | [optional] 
**value** | **str** | The value that was sent in the transaction (ETH/BNB/etc..) | 
**value_formatted** | **str** | The value that was sent in the transaction (ETH/BNB/etc..) in decimal format | 
**direction** | **str** | The direction of the transfer | [optional] 
**internal_transaction** | **bool** | Indicates if the transaction is internal | 
**token_symbol** | **str** | The symbol of the token transferred | 
**token_logo** | **str** | The logo of the token transferred | 

## Example

```python
from moralis_evm.models.native_transfer import NativeTransfer

# TODO update the JSON string below
json = "{}"
# create an instance of NativeTransfer from a JSON string
native_transfer_instance = NativeTransfer.from_json(json)
# print the JSON string representation of the object
print(NativeTransfer.to_json())

# convert the object into a dict
native_transfer_dict = native_transfer_instance.to_dict()
# create an instance of NativeTransfer from a dict
native_transfer_from_dict = NativeTransfer.from_dict(native_transfer_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


