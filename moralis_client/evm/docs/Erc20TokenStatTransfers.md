# Erc20TokenStatTransfers

ERC20 Token transfer stats

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total** | **str** | The number of transfers of the token | 

## Example

```python
from moralis_evm.models.erc20_token_stat_transfers import Erc20TokenStatTransfers

# TODO update the JSON string below
json = "{}"
# create an instance of Erc20TokenStatTransfers from a JSON string
erc20_token_stat_transfers_instance = Erc20TokenStatTransfers.from_json(json)
# print the JSON string representation of the object
print(Erc20TokenStatTransfers.to_json())

# convert the object into a dict
erc20_token_stat_transfers_dict = erc20_token_stat_transfers_instance.to_dict()
# create an instance of Erc20TokenStatTransfers from a dict
erc20_token_stat_transfers_from_dict = Erc20TokenStatTransfers.from_dict(erc20_token_stat_transfers_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


