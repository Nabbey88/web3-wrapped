# NftTransferCollection


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**page** | **int** | The current page of the result | 
**page_size** | **int** | The number of results per page | 
**cursor** | **str** | The cursor to get to the next page | 
**result** | [**List[NftTransfer]**](NftTransfer.md) |  | 
**block_exists** | **bool** | Indicator if the block exists | [optional] 
**index_complete** | **bool** | Indicator if the block is fully indexed | [optional] 

## Example

```python
from moralis_evm.models.nft_transfer_collection import NftTransferCollection

# TODO update the JSON string below
json = "{}"
# create an instance of NftTransferCollection from a JSON string
nft_transfer_collection_instance = NftTransferCollection.from_json(json)
# print the JSON string representation of the object
print(NftTransferCollection.to_json())

# convert the object into a dict
nft_transfer_collection_dict = nft_transfer_collection_instance.to_dict()
# create an instance of NftTransferCollection from a dict
nft_transfer_collection_from_dict = NftTransferCollection.from_dict(nft_transfer_collection_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


