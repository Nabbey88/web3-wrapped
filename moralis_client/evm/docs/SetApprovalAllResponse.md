# SetApprovalAllResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**set_approvals_all** | [**List[SetApprovalAllData]**](SetApprovalAllData.md) |  | [optional] 

## Example

```python
from moralis_evm.models.set_approval_all_response import SetApprovalAllResponse

# TODO update the JSON string below
json = "{}"
# create an instance of SetApprovalAllResponse from a JSON string
set_approval_all_response_instance = SetApprovalAllResponse.from_json(json)
# print the JSON string representation of the object
print(SetApprovalAllResponse.to_json())

# convert the object into a dict
set_approval_all_response_dict = set_approval_all_response_instance.to_dict()
# create an instance of SetApprovalAllResponse from a dict
set_approval_all_response_from_dict = SetApprovalAllResponse.from_dict(set_approval_all_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


