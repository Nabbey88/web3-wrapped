# TokenApprovalSpender


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**address** | **str** | The address of the spender | [optional] 
**address_label** | **str** | The label of the spender | [optional] 
**entity** | **str** | The entity of the spender | [optional] 
**entity_logo** | **str** | The logo of the spender | [optional] 

## Example

```python
from moralis_evm.models.token_approval_spender import TokenApprovalSpender

# TODO update the JSON string below
json = "{}"
# create an instance of TokenApprovalSpender from a JSON string
token_approval_spender_instance = TokenApprovalSpender.from_json(json)
# print the JSON string representation of the object
print(TokenApprovalSpender.to_json())

# convert the object into a dict
token_approval_spender_dict = token_approval_spender_instance.to_dict()
# create an instance of TokenApprovalSpender from a dict
token_approval_spender_from_dict = TokenApprovalSpender.from_dict(token_approval_spender_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


