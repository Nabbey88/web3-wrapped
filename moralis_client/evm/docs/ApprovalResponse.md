# ApprovalResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**approvals** | [**List[ApprovalData]**](ApprovalData.md) |  | [optional] 

## Example

```python
from moralis_evm.models.approval_response import ApprovalResponse

# TODO update the JSON string below
json = "{}"
# create an instance of ApprovalResponse from a JSON string
approval_response_instance = ApprovalResponse.from_json(json)
# print the JSON string representation of the object
print(ApprovalResponse.to_json())

# convert the object into a dict
approval_response_dict = approval_response_instance.to_dict()
# create an instance of ApprovalResponse from a dict
approval_response_from_dict = ApprovalResponse.from_dict(approval_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


