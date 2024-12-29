# WalletHistoryNftTransfer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token_address** | **str** | The address of the NFT contract | 
**token_id** | **str** | The token ID of the NFT | 
**from_address_entity** | **str** | The from address entity | [optional] 
**from_address_entity_logo** | **str** | The logo of the from address entity | [optional] 
**from_address** | **str** | The address that sent the NFT | 
**from_address_label** | **str** | The label of the from address | [optional] 
**to_address_entity** | **str** | The to address entity | [optional] 
**to_address_entity_logo** | **str** | The logo of the to address entity | [optional] 
**to_address** | **str** | The address that received the NFT | [optional] 
**to_address_label** | **str** | The label of the to address | [optional] 
**value** | **str** | The value that was sent in the transaction (ETH/BNB/etc..) | 
**amount** | **str** | The number of tokens transferred | 
**contract_type** | **str** | The type of NFT contract standard | 
**transaction_type** | **str** | The transaction type | 
**log_index** | **int** | The log index | 
**operator** | **str** | The operator present only for ERC1155 transfers | [optional] 
**possible_spam** | **bool** | Indicates if a contract is possibly a spam contract | 
**verified_collection** | **bool** | Indicates if a contract is verified | [optional] 
**direction** | **str** | The direction of the transfer | 
**collection_logo** | **str** | The logo of the collection | [optional] 
**collection_banner_image** | **str** | The banner image of the collection | [optional] 
**normalized_metadata** | [**NormalizedMetadata**](NormalizedMetadata.md) |  | [optional] 

## Example

```python
from moralis_evm.models.wallet_history_nft_transfer import WalletHistoryNftTransfer

# TODO update the JSON string below
json = "{}"
# create an instance of WalletHistoryNftTransfer from a JSON string
wallet_history_nft_transfer_instance = WalletHistoryNftTransfer.from_json(json)
# print the JSON string representation of the object
print(WalletHistoryNftTransfer.to_json())

# convert the object into a dict
wallet_history_nft_transfer_dict = wallet_history_nft_transfer_instance.to_dict()
# create an instance of WalletHistoryNftTransfer from a dict
wallet_history_nft_transfer_from_dict = WalletHistoryNftTransfer.from_dict(wallet_history_nft_transfer_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


