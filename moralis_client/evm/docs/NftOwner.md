# NftOwner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token_address** | **str** | The address of the NFT contract | 
**token_id** | **str** | The token ID of the NFT | 
**contract_type** | **str** | The type of NFT contract standard | 
**owner_of** | **str** | The wallet address of the owner of the NFT | 
**block_number** | **str** | The block number when the amount or owner changed | 
**block_number_minted** | **str** | The block number when the NFT was minted | 
**token_uri** | **str** | The URI to the metadata of the token | [optional] 
**metadata** | **str** | The metadata of the token | [optional] 
**normalized_metadata** | [**NormalizedMetadata**](NormalizedMetadata.md) |  | [optional] 
**media** | [**Media**](Media.md) |  | [optional] 
**amount** | **str** | The number of this item the user owns (used by ERC1155) | [optional] 
**name** | **str** | The name of the NFT contract | 
**symbol** | **str** | The symbol of the NFT contract | 
**token_hash** | **str** | The token hash | 
**rarity_rank** | **float** | The rarity rank | [optional] 
**rarity_percentage** | **float** | The rarity percentage | [optional] 
**rarity_label** | **str** | The rarity label | [optional] 
**last_token_uri_sync** | **str** | When the token_uri was last updated | 
**last_metadata_sync** | **str** | When the metadata was last updated | 
**possible_spam** | **bool** | Indicates if a contract is possibly a spam contract | 
**verified_collection** | **bool** | Indicates if a contract is verified | [optional] 
**floor_price** | **str** | The floor price of the NFT | [optional] 
**floor_price_usd** | **str** | The floor price of the NFT in USD | [optional] 
**floor_price_currency** | **str** | The currency of the floor price | [optional] 

## Example

```python
from moralis_evm.models.nft_owner import NftOwner

# TODO update the JSON string below
json = "{}"
# create an instance of NftOwner from a JSON string
nft_owner_instance = NftOwner.from_json(json)
# print the JSON string representation of the object
print(NftOwner.to_json())

# convert the object into a dict
nft_owner_dict = nft_owner_instance.to_dict()
# create an instance of NftOwner from a dict
nft_owner_from_dict = NftOwner.from_dict(nft_owner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


