# Erc20Allowance


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**allowance** | **str** | The allowance | 

## Example

```python
from moralis_evm.models.erc20_allowance import Erc20Allowance

# TODO update the JSON string below
json = "{}"
# create an instance of Erc20Allowance from a JSON string
erc20_allowance_instance = Erc20Allowance.from_json(json)
# print the JSON string representation of the object
print(Erc20Allowance.to_json())

# convert the object into a dict
erc20_allowance_dict = erc20_allowance_instance.to_dict()
# create an instance of Erc20Allowance from a dict
erc20_allowance_from_dict = Erc20Allowance.from_dict(erc20_allowance_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


