# ContractSpenderDetails


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**address** | **str** |  | 
**address_label** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**symbol** | **str** |  | [optional] 
**logo** | **str** |  | [optional] 

## Example

```python
from moralis_evm.models.contract_spender_details import ContractSpenderDetails

# TODO update the JSON string below
json = "{}"
# create an instance of ContractSpenderDetails from a JSON string
contract_spender_details_instance = ContractSpenderDetails.from_json(json)
# print the JSON string representation of the object
print(ContractSpenderDetails.to_json())

# convert the object into a dict
contract_spender_details_dict = contract_spender_details_instance.to_dict()
# create an instance of ContractSpenderDetails from a dict
contract_spender_details_from_dict = ContractSpenderDetails.from_dict(contract_spender_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


