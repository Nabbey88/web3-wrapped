# NftTokenStat


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**owners** | [**NftTokenStatOwners**](NftTokenStatOwners.md) |  | 
**transfers** | [**NftTokenStatTransfers**](NftTokenStatTransfers.md) |  | 

## Example

```python
from moralis_evm.models.nft_token_stat import NftTokenStat

# TODO update the JSON string below
json = "{}"
# create an instance of NftTokenStat from a JSON string
nft_token_stat_instance = NftTokenStat.from_json(json)
# print the JSON string representation of the object
print(NftTokenStat.to_json())

# convert the object into a dict
nft_token_stat_dict = nft_token_stat_instance.to_dict()
# create an instance of NftTokenStat from a dict
nft_token_stat_from_dict = NftTokenStat.from_dict(nft_token_stat_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


