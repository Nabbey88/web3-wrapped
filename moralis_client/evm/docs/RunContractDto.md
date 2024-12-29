# RunContractDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**abi** | **List[object]** | The contract ABI | 
**params** | **object** | The params for the given function | [optional] 

## Example

```python
from moralis_evm.models.run_contract_dto import RunContractDto

# TODO update the JSON string below
json = "{}"
# create an instance of RunContractDto from a JSON string
run_contract_dto_instance = RunContractDto.from_json(json)
# print the JSON string representation of the object
print(RunContractDto.to_json())

# convert the object into a dict
run_contract_dto_dict = run_contract_dto_instance.to_dict()
# create an instance of RunContractDto from a dict
run_contract_dto_from_dict = RunContractDto.from_dict(run_contract_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


