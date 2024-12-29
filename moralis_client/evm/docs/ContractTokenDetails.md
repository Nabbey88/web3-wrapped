# ContractTokenDetails


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**address** | **str** |  | 
**address_label** | **str** |  | [optional] 
**token_name** | **str** |  | 
**token_logo** | **str** |  | 
**token_symbol** | **str** |  | 

## Example

```python
from moralis_evm.models.contract_token_details import ContractTokenDetails

# TODO update the JSON string below
json = "{}"
# create an instance of ContractTokenDetails from a JSON string
contract_token_details_instance = ContractTokenDetails.from_json(json)
# print the JSON string representation of the object
print(ContractTokenDetails.to_json())

# convert the object into a dict
contract_token_details_dict = contract_token_details_instance.to_dict()
# create an instance of ContractTokenDetails from a dict
contract_token_details_from_dict = ContractTokenDetails.from_dict(contract_token_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


