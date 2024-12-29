# Nft


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token_address** | **str** | The address of the NFT contract | 
**token_id** | **str** | The token ID of the NFT | 
**owner_of** | **str** | The wallet address of the owner of the NFT | [optional] 
**token_hash** | **str** | The token hash | [optional] 
**block_number** | **str** | The block number when the amount or owner changed | [optional] 
**block_number_minted** | **str** | The block number when the NFT was minted | [optional] 
**contract_type** | **str** | The type of NFT contract standard | 
**token_uri** | **str** | The URI to the metadata of the token | [optional] 
**metadata** | **str** | The metadata of the token | [optional] 
**normalized_metadata** | [**NormalizedMetadata**](NormalizedMetadata.md) |  | [optional] 
**media** | [**Media**](Media.md) |  | [optional] 
**minter_address** | **str** | The address that minted the NFT | [optional] 
**last_token_uri_sync** | **str** | When the token_uri was last updated | [optional] 
**last_metadata_sync** | **str** | When the metadata was last updated | [optional] 
**amount** | **str** | The quantity of this item that the user owns (used by ERC1155) | [optional] 
**name** | **str** | The name of the NFT contract | 
**symbol** | **str** | The symbol of the NFT contract | 
**possible_spam** | **bool** | Indicates if a contract is possibly a spam contract | 
**verified_collection** | **bool** | Indicates if a contract is verified | [optional] 
**rarity_rank** | **float** | The rarity rank | [optional] 
**rarity_percentage** | **float** | The rarity percentage | [optional] 
**rarity_label** | **str** | The rarity label | [optional] 
**last_sale** | [**NftLastSale**](NftLastSale.md) |  | [optional] 
**floor_price** | **str** | The floor price of the NFT | [optional] 
**floor_price_usd** | **str** | The floor price of the NFT in USD | [optional] 
**floor_price_currency** | **str** | The currency of the floor price | [optional] 

## Example

```python
from moralis_evm.models.nft import Nft

# TODO update the JSON string below
json = "{}"
# create an instance of Nft from a JSON string
nft_instance = Nft.from_json(json)
# print the JSON string representation of the object
print(Nft.to_json())

# convert the object into a dict
nft_dict = nft_instance.to_dict()
# create an instance of Nft from a dict
nft_from_dict = Nft.from_dict(nft_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


