# WalletHistoryTransaction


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
**input** | **str** |  | [optional] 
**receipt_cumulative_gas_used** | **str** |  | 
**receipt_gas_used** | **str** |  | 
**receipt_contract_address** | **str** |  | [optional] 
**receipt_status** | **str** |  | 
**transaction_fee** | **str** |  | [optional] 
**block_timestamp** | **str** | The block timestamp | 
**block_number** | **str** | The block number | 
**block_hash** | **str** | The hash of the block | 
**internal_transactions** | [**List[InternalTransaction]**](InternalTransaction.md) | The internal transactions of the transaction | [optional] 
**category** | [**ETransactionCategory**](ETransactionCategory.md) |  | 
**contract_interactions** | [**ResolveContractInteractionResponse**](ResolveContractInteractionResponse.md) |  | 
**possible_spam** | **bool** | Is transaction possible spam | [optional] 
**method_label** | **str** | The label of the method called if any called | [optional] 
**summary** | **str** | Summary of what happened on the transaction | 
**nft_transfers** | [**List[WalletHistoryNftTransfer]**](WalletHistoryNftTransfer.md) |  | 
**erc20_transfers** | [**List[WalletHistoryErc20Transfer]**](WalletHistoryErc20Transfer.md) |  | 
**native_transfers** | [**List[NativeTransfer]**](NativeTransfer.md) |  | 
**logs** | [**List[LogVerbose]**](LogVerbose.md) |  | [optional] 

## Example

```python
from moralis_evm.models.wallet_history_transaction import WalletHistoryTransaction

# TODO update the JSON string below
json = "{}"
# create an instance of WalletHistoryTransaction from a JSON string
wallet_history_transaction_instance = WalletHistoryTransaction.from_json(json)
# print the JSON string representation of the object
print(WalletHistoryTransaction.to_json())

# convert the object into a dict
wallet_history_transaction_dict = wallet_history_transaction_instance.to_dict()
# create an instance of WalletHistoryTransaction from a dict
wallet_history_transaction_from_dict = WalletHistoryTransaction.from_dict(wallet_history_transaction_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


