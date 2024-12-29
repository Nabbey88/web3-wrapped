# NftWalletCollections


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** | The syncing status of the address [SYNCING/SYNCED] | [optional] 
**page** | **int** | The current page of the result | [optional] 
**page_size** | **int** | The number of results per page | [optional] 
**cursor** | **str** | The cursor to get to the next page | [optional] 
**result** | [**List[NftCollections]**](NftCollections.md) |  | 

## Example

```python
from moralis_evm.models.nft_wallet_collections import NftWalletCollections

# TODO update the JSON string below
json = "{}"
# create an instance of NftWalletCollections from a JSON string
nft_wallet_collections_instance = NftWalletCollections.from_json(json)
# print the JSON string representation of the object
print(NftWalletCollections.to_json())

# convert the object into a dict
nft_wallet_collections_dict = nft_wallet_collections_instance.to_dict()
# create an instance of NftWalletCollections from a dict
nft_wallet_collections_from_dict = NftWalletCollections.from_dict(nft_wallet_collections_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


