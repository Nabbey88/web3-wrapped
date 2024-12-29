# NftContractMetadata


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token_address** | **str** | The address of the token contract | 
**name** | **str** | The name of the token contract | 
**synced_at** | **str** | Timestamp of when the contract was last synced with the node | [optional] 
**symbol** | **str** | The symbol of the NFT contract | 
**contract_type** | **str** | The type of NFT contract | 
**possible_spam** | **bool** | Indicates if a contract is possibly a spam contract | 
**verified_collection** | **bool** | Indicates if a contract is verified | 
**collection_logo** | **str** | The logo of the collection | [optional] 
**collection_banner_image** | **str** | The banner image of the collection | [optional] 
**collection_category** | **str** | The category of the collection | [optional] 
**project_url** | **str** | The project url of the collection | [optional] 
**wiki_url** | **str** | The wiki url of the collection | [optional] 
**discord_url** | **str** | The discord url of the collection | [optional] 
**telegram_url** | **str** | The telegram url of the collection | [optional] 
**twitter_username** | **str** | The twitter username of the collection | [optional] 
**instagram_username** | **str** | The instagram username of the collection | [optional] 
**floor_price** | **str** | The floor price of the contract | [optional] 
**floor_price_usd** | **str** | The floor price of the contract in USD | [optional] 
**floor_price_currency** | **str** | The currency of the floor price | [optional] 

## Example

```python
from moralis_evm.models.nft_contract_metadata import NftContractMetadata

# TODO update the JSON string below
json = "{}"
# create an instance of NftContractMetadata from a JSON string
nft_contract_metadata_instance = NftContractMetadata.from_json(json)
# print the JSON string representation of the object
print(NftContractMetadata.to_json())

# convert the object into a dict
nft_contract_metadata_dict = nft_contract_metadata_instance.to_dict()
# create an instance of NftContractMetadata from a dict
nft_contract_metadata_from_dict = NftContractMetadata.from_dict(nft_contract_metadata_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


