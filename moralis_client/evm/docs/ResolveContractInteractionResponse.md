# ResolveContractInteractionResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**approvals** | [**List[ApprovalData]**](ApprovalData.md) |  | [optional] 
**revokes** | [**List[ApprovalData]**](ApprovalData.md) |  | [optional] 
**set_approvals_all** | [**List[SetApprovalAllData]**](SetApprovalAllData.md) |  | [optional] 
**set_revokes_all** | [**List[SetApprovalAllData]**](SetApprovalAllData.md) |  | [optional] 

## Example

```python
from moralis_evm.models.resolve_contract_interaction_response import ResolveContractInteractionResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ResolveContractInteractionResponse from a JSON string
resolve_contract_interaction_response_instance = ResolveContractInteractionResponse.from_json(json)
# print the JSON string representation of the object
print(ResolveContractInteractionResponse.to_json())

# convert the object into a dict
resolve_contract_interaction_response_dict = resolve_contract_interaction_response_instance.to_dict()
# create an instance of ResolveContractInteractionResponse from a dict
resolve_contract_interaction_response_from_dict = ResolveContractInteractionResponse.from_dict(resolve_contract_interaction_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


