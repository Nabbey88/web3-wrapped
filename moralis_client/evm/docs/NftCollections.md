# NftCollections


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token_address** | **str** | The address of the NFT contract | 
**contract_type** | **str** | The type of NFT contract standard | 
**name** | **str** | The name of the NFT contract | 
**symbol** | **str** | The symbol of the NFT contract | 
**possible_spam** | **bool** | Indicates if a contract is possibly a spam contract | 
**verified_collection** | **bool** | Indicates if a contract is verified | 
**count** | **int** | The number of tokens the wallet holds in this collection | [optional] 
**collection_logo** | **str** | The logo of the collection | [optional] 
**collection_banner_image** | **str** | The banner image of the collection | [optional] 
**floor_price** | **str** | The floor price of the contract | [optional] 
**floor_price_usd** | **str** | The floor price of the contract in USD | [optional] 
**floor_price_currency** | **str** | The currency of the floor price | [optional] 

## Example

```python
from moralis_evm.models.nft_collections import NftCollections

# TODO update the JSON string below
json = "{}"
# create an instance of NftCollections from a JSON string
nft_collections_instance = NftCollections.from_json(json)
# print the JSON string representation of the object
print(NftCollections.to_json())

# convert the object into a dict
nft_collections_dict = nft_collections_instance.to_dict()
# create an instance of NftCollections from a dict
nft_collections_from_dict = NftCollections.from_dict(nft_collections_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


