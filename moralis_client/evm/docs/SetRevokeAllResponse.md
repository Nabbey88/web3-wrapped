# SetRevokeAllResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**set_revokes_all** | [**List[SetApprovalAllData]**](SetApprovalAllData.md) |  | [optional] 

## Example

```python
from moralis_evm.models.set_revoke_all_response import SetRevokeAllResponse

# TODO update the JSON string below
json = "{}"
# create an instance of SetRevokeAllResponse from a JSON string
set_revoke_all_response_instance = SetRevokeAllResponse.from_json(json)
# print the JSON string representation of the object
print(SetRevokeAllResponse.to_json())

# convert the object into a dict
set_revoke_all_response_dict = set_revoke_all_response_instance.to_dict()
# create an instance of SetRevokeAllResponse from a dict
set_revoke_all_response_from_dict = SetRevokeAllResponse.from_dict(set_revoke_all_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


