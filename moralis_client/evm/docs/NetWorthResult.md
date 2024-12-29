# NetWorthResult


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total_networth_usd** | **str** | The total networth in USD | 
**chains** | [**List[ChainNetWorth]**](ChainNetWorth.md) |  | 
**unsupported_chain_ids** | **List[str]** | The chain ids that are not supported | [optional] 
**unavailable_chains** | [**List[UnavailableChainNetWorth]**](UnavailableChainNetWorth.md) | The chains that are not available during the request | [optional] 

## Example

```python
from moralis_evm.models.net_worth_result import NetWorthResult

# TODO update the JSON string below
json = "{}"
# create an instance of NetWorthResult from a JSON string
net_worth_result_instance = NetWorthResult.from_json(json)
# print the JSON string representation of the object
print(NetWorthResult.to_json())

# convert the object into a dict
net_worth_result_dict = net_worth_result_instance.to_dict()
# create an instance of NetWorthResult from a dict
net_worth_result_from_dict = NetWorthResult.from_dict(net_worth_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


