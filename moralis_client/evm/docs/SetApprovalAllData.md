# SetApprovalAllData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token** | [**TokenDetails**](TokenDetails.md) |  | [optional] 
**operator** | [**SpenderDetails**](SpenderDetails.md) |  | [optional] 

## Example

```python
from moralis_evm.models.set_approval_all_data import SetApprovalAllData

# TODO update the JSON string below
json = "{}"
# create an instance of SetApprovalAllData from a JSON string
set_approval_all_data_instance = SetApprovalAllData.from_json(json)
# print the JSON string representation of the object
print(SetApprovalAllData.to_json())

# convert the object into a dict
set_approval_all_data_dict = set_approval_all_data_instance.to_dict()
# create an instance of SetApprovalAllData from a dict
set_approval_all_data_from_dict = SetApprovalAllData.from_dict(set_approval_all_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


