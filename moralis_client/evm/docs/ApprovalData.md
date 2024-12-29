# ApprovalData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**value** | **str** |  | [optional] 
**value_formatted** | **str** |  | [optional] 
**token** | [**TokenDetails**](TokenDetails.md) |  | [optional] 
**spender** | [**SpenderDetails**](SpenderDetails.md) |  | [optional] 

## Example

```python
from moralis_evm.models.approval_data import ApprovalData

# TODO update the JSON string below
json = "{}"
# create an instance of ApprovalData from a JSON string
approval_data_instance = ApprovalData.from_json(json)
# print the JSON string representation of the object
print(ApprovalData.to_json())

# convert the object into a dict
approval_data_dict = approval_data_instance.to_dict()
# create an instance of ApprovalData from a dict
approval_data_from_dict = ApprovalData.from_dict(approval_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


