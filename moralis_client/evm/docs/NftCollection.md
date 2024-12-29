# NftCollection


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**page** | **int** | The current page of the result | [optional] 
**page_size** | **int** | The number of results per page | [optional] 
**cursor** | **str** | The cursor to get to the next page | [optional] 
**result** | [**List[Nft]**](Nft.md) |  | 

## Example

```python
from moralis_evm.models.nft_collection import NftCollection

# TODO update the JSON string below
json = "{}"
# create an instance of NftCollection from a JSON string
nft_collection_instance = NftCollection.from_json(json)
# print the JSON string representation of the object
print(NftCollection.to_json())

# convert the object into a dict
nft_collection_dict = nft_collection_instance.to_dict()
# create an instance of NftCollection from a dict
nft_collection_from_dict = NftCollection.from_dict(nft_collection_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


