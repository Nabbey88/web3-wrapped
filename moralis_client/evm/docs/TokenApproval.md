# TokenApproval


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**block_number** | **str** | The block number | 
**block_timestamp** | **str** | The block timestamp | [optional] 
**transaction_hash** | **str** | The transaction hash | [optional] 
**value** | **str** | The native price of the token | 
**value_formatted** | **str** | The value that was sent in the transaction (ETH/BNB/etc..) in decimal format | [optional] 
**token** | [**TokenApprovalToken**](TokenApprovalToken.md) |  | 
**spender** | [**TokenApprovalSpender**](TokenApprovalSpender.md) |  | 

## Example

```python
from moralis_evm.models.token_approval import TokenApproval

# TODO update the JSON string below
json = "{}"
# create an instance of TokenApproval from a JSON string
token_approval_instance = TokenApproval.from_json(json)
# print the JSON string representation of the object
print(TokenApproval.to_json())

# convert the object into a dict
token_approval_dict = token_approval_instance.to_dict()
# create an instance of TokenApproval from a dict
token_approval_from_dict = TokenApproval.from_dict(token_approval_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


