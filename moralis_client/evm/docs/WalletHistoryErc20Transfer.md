# WalletHistoryErc20Transfer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token_name** | **str** |  | 
**token_symbol** | **str** |  | 
**token_logo** | **str** |  | 
**token_decimals** | **str** |  | 
**address** | **str** | The address of the token | 
**block_timestamp** | **str** | The block timestamp | [optional] 
**to_address_entity** | **str** | The to address entity | [optional] 
**to_address_entity_logo** | **str** | The logo of the to address entity | [optional] 
**to_address** | **str** | The recipient | [optional] 
**to_address_label** | **str** | The label of the to address | [optional] 
**from_address_entity** | **str** | The from address entity | [optional] 
**from_address_entity_logo** | **str** | The logo of the from address entity | [optional] 
**from_address** | **str** | The sender | 
**from_address_label** | **str** | The label of the from address | [optional] 
**value** | **str** | The value that was transfered (in wei) | 
**value_formatted** | **str** | The value that was transfered decimal format | 
**log_index** | **int** | The log index of the transfer within the block | 
**possible_spam** | **bool** | Indicates if a contract is possibly a spam contract | 
**verified_contract** | **bool** | Indicates if a contract is verified | 

## Example

```python
from moralis_evm.models.wallet_history_erc20_transfer import WalletHistoryErc20Transfer

# TODO update the JSON string below
json = "{}"
# create an instance of WalletHistoryErc20Transfer from a JSON string
wallet_history_erc20_transfer_instance = WalletHistoryErc20Transfer.from_json(json)
# print the JSON string representation of the object
print(WalletHistoryErc20Transfer.to_json())

# convert the object into a dict
wallet_history_erc20_transfer_dict = wallet_history_erc20_transfer_instance.to_dict()
# create an instance of WalletHistoryErc20Transfer from a dict
wallet_history_erc20_transfer_from_dict = WalletHistoryErc20Transfer.from_dict(wallet_history_erc20_transfer_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


