# ChainNetWorth


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**chain** | **str** | The chain | 
**native_balance** | **str** | The native balance | 
**native_balance_formatted** | **str** | The native balance formatted | 
**native_balance_usd** | **str** | The native balance in USD | 
**token_balance_usd** | **str** | The token balance in USD | 
**networth_usd** | **str** | The networth in USD | 

## Example

```python
from moralis_evm.models.chain_net_worth import ChainNetWorth

# TODO update the JSON string below
json = "{}"
# create an instance of ChainNetWorth from a JSON string
chain_net_worth_instance = ChainNetWorth.from_json(json)
# print the JSON string representation of the object
print(ChainNetWorth.to_json())

# convert the object into a dict
chain_net_worth_dict = chain_net_worth_instance.to_dict()
# create an instance of ChainNetWorth from a dict
chain_net_worth_from_dict = ChainNetWorth.from_dict(chain_net_worth_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


