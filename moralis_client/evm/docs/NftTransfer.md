# NftTransfer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token_address** | **str** | The address of the NFT contract | 
**token_id** | **str** | The token ID of the NFT | 
**from_address_entity** | **str** | The from address entity | [optional] 
**from_address_entity_logo** | **str** | The logo of the from address entity | [optional] 
**from_address** | **str** | The address that sent the NFT | [optional] 
**from_address_label** | **str** | The label of the from address | [optional] 
**to_address_entity** | **str** | The to address entity | [optional] 
**to_address_entity_logo** | **str** | The logo of the to address entity | [optional] 
**to_address** | **str** | The address that received the NFT | [optional] 
**to_address_label** | **str** | The label of the to address | [optional] 
**value** | **str** | The value that was sent in the transaction (ETH/BNB/etc..) | [optional] 
**amount** | **str** | The number of tokens transferred | [optional] 
**contract_type** | **str** | The type of NFT contract standard | 
**block_number** | **str** | The block number of the transaction | 
**block_timestamp** | **str** | The block timestamp | 
**block_hash** | **str** | The block hash of the transaction | 
**transaction_hash** | **str** | The transaction hash | 
**transaction_type** | **str** | The transaction type | [optional] 
**transaction_index** | **int** | The transaction index | [optional] 
**log_index** | **int** | The log index | 
**operator** | **str** | The operator present only for ERC1155 transfers | [optional] 
**possible_spam** | **bool** | Indicates if a contract is possibly a spam contract | 
**verified_collection** | **bool** | Indicates if a contract is verified | [optional] 
**last_sale** | [**NftTransferLastSale**](NftTransferLastSale.md) |  | [optional] 

## Example

```python
from moralis_evm.models.nft_transfer import NftTransfer

# TODO update the JSON string below
json = "{}"
# create an instance of NftTransfer from a JSON string
nft_transfer_instance = NftTransfer.from_json(json)
# print the JSON string representation of the object
print(NftTransfer.to_json())

# convert the object into a dict
nft_transfer_dict = nft_transfer_instance.to_dict()
# create an instance of NftTransfer from a dict
nft_transfer_from_dict = NftTransfer.from_dict(nft_transfer_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


