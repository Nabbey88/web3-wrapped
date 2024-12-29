# CommonContractData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**value** | **str** |  | 
**value_formatted** | **str** |  | [optional] 
**token** | [**ContractTokenDetails**](ContractTokenDetails.md) |  | 
**spender** | [**ContractSpenderDetails**](ContractSpenderDetails.md) |  | 

## Example

```python
from moralis_evm.models.common_contract_data import CommonContractData

# TODO update the JSON string below
json = "{}"
# create an instance of CommonContractData from a JSON string
common_contract_data_instance = CommonContractData.from_json(json)
# print the JSON string representation of the object
print(CommonContractData.to_json())

# convert the object into a dict
common_contract_data_dict = common_contract_data_instance.to_dict()
# create an instance of CommonContractData from a dict
common_contract_data_from_dict = CommonContractData.from_dict(common_contract_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


