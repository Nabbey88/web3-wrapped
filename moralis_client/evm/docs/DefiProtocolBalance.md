# DefiProtocolBalance


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total_usd_value** | **float** | The total USD value of the protocol | 
**total_unclaimed_usd_value** | **float** | The total unclaimed USD value of the protocol | [optional] 
**positions** | **float** | The number of positions | 

## Example

```python
from moralis_evm.models.defi_protocol_balance import DefiProtocolBalance

# TODO update the JSON string below
json = "{}"
# create an instance of DefiProtocolBalance from a JSON string
defi_protocol_balance_instance = DefiProtocolBalance.from_json(json)
# print the JSON string representation of the object
print(DefiProtocolBalance.to_json())

# convert the object into a dict
defi_protocol_balance_dict = defi_protocol_balance_instance.to_dict()
# create an instance of DefiProtocolBalance from a dict
defi_protocol_balance_from_dict = DefiProtocolBalance.from_dict(defi_protocol_balance_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


