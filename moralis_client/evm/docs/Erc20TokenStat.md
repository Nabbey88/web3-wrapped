# Erc20TokenStat


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**transfers** | [**Erc20TokenStatTransfers**](Erc20TokenStatTransfers.md) |  | 

## Example

```python
from moralis_evm.models.erc20_token_stat import Erc20TokenStat

# TODO update the JSON string below
json = "{}"
# create an instance of Erc20TokenStat from a JSON string
erc20_token_stat_instance = Erc20TokenStat.from_json(json)
# print the JSON string representation of the object
print(Erc20TokenStat.to_json())

# convert the object into a dict
erc20_token_stat_dict = erc20_token_stat_instance.to_dict()
# create an instance of Erc20TokenStat from a dict
erc20_token_stat_from_dict = Erc20TokenStat.from_dict(erc20_token_stat_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


