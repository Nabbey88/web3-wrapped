# WalletApprovals


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**page** | **int** | The current page of the result | 
**page_size** | **int** | The number of results per page | 
**cursor** | **str** | The cursor to get to the next page | 
**result** | [**List[TokenApproval]**](TokenApproval.md) |  | 

## Example

```python
from moralis_evm.models.wallet_approvals import WalletApprovals

# TODO update the JSON string below
json = "{}"
# create an instance of WalletApprovals from a JSON string
wallet_approvals_instance = WalletApprovals.from_json(json)
# print the JSON string representation of the object
print(WalletApprovals.to_json())

# convert the object into a dict
wallet_approvals_dict = wallet_approvals_instance.to_dict()
# create an instance of WalletApprovals from a dict
wallet_approvals_from_dict = WalletApprovals.from_dict(wallet_approvals_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


