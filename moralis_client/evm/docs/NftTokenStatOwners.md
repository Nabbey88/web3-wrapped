# NftTokenStatOwners

NFT token owner stats

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**current** | **str** | The number of current owners of the nft token | 

## Example

```python
from moralis_evm.models.nft_token_stat_owners import NftTokenStatOwners

# TODO update the JSON string below
json = "{}"
# create an instance of NftTokenStatOwners from a JSON string
nft_token_stat_owners_instance = NftTokenStatOwners.from_json(json)
# print the JSON string representation of the object
print(NftTokenStatOwners.to_json())

# convert the object into a dict
nft_token_stat_owners_dict = nft_token_stat_owners_instance.to_dict()
# create an instance of NftTokenStatOwners from a dict
nft_token_stat_owners_from_dict = NftTokenStatOwners.from_dict(nft_token_stat_owners_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


