# NftOwnerCollection


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** | The syncing status of the address [SYNCING/SYNCED] | [optional] 
**page** | **int** | The current page of the result | [optional] 
**page_size** | **int** | The number of results per page | [optional] 
**cursor** | **str** | The cursor to get to the next page | [optional] 
**result** | [**List[NftOwner]**](NftOwner.md) |  | 

## Example

```python
from moralis_evm.models.nft_owner_collection import NftOwnerCollection

# TODO update the JSON string below
json = "{}"
# create an instance of NftOwnerCollection from a JSON string
nft_owner_collection_instance = NftOwnerCollection.from_json(json)
# print the JSON string representation of the object
print(NftOwnerCollection.to_json())

# convert the object into a dict
nft_owner_collection_dict = nft_owner_collection_instance.to_dict()
# create an instance of NftOwnerCollection from a dict
nft_owner_collection_from_dict = NftOwnerCollection.from_dict(nft_owner_collection_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


