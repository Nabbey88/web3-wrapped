# TokenApprovalToken


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**address** | **str** | The address of the token | [optional] 
**address_label** | **str** | The label of the token | [optional] 
**name** | **str** | The name of the token | [optional] 
**symbol** | **str** | The symbol of the token | [optional] 
**logo** | **str** | The logo of the token | [optional] 
**possible_spam** | **bool** | Indicates if the token is a possible spam | [optional] 
**verified_contract** | **bool** | Indicates if the token is verified | [optional] 
**current_balance** | **str** | The current balance of the token | [optional] 
**current_balance_formatted** | **str** | The current balance of the token in decimal format | [optional] 
**usd_price** | **str** | The current price of the token in USD | [optional] 
**usd_at_risk** | **str** | The amount of USD approve potentially at risk | [optional] 

## Example

```python
from moralis_evm.models.token_approval_token import TokenApprovalToken

# TODO update the JSON string below
json = "{}"
# create an instance of TokenApprovalToken from a JSON string
token_approval_token_instance = TokenApprovalToken.from_json(json)
# print the JSON string representation of the object
print(TokenApprovalToken.to_json())

# convert the object into a dict
token_approval_token_dict = token_approval_token_instance.to_dict()
# create an instance of TokenApprovalToken from a dict
token_approval_token_from_dict = TokenApprovalToken.from_dict(token_approval_token_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


