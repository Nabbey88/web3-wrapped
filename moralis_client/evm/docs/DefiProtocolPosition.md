# DefiProtocolPosition


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**label** | **str** | The label of the position | 
**tokens** | [**List[DefiTokenBalance]**](DefiTokenBalance.md) |  | 
**address** | **str** | The address of the position | [optional] 
**balance_usd** | **float** | The balance in USD | 
**total_unclaimed_usd_value** | **float** | The total unclaimed USD value of the position | 
**position_details** | [**DefiPositionDetails**](.md) |  | [optional] 

## Example

```python
from moralis_evm.models.defi_protocol_position import DefiProtocolPosition

# TODO update the JSON string below
json = "{}"
# create an instance of DefiProtocolPosition from a JSON string
defi_protocol_position_instance = DefiProtocolPosition.from_json(json)
# print the JSON string representation of the object
print(DefiProtocolPosition.to_json())

# convert the object into a dict
defi_protocol_position_dict = defi_protocol_position_instance.to_dict()
# create an instance of DefiProtocolPosition from a dict
defi_protocol_position_from_dict = DefiProtocolPosition.from_dict(defi_protocol_position_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


