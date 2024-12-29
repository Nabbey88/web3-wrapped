# ContractsReviewItem


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**contract_address** | **str** | The contract address | 
**reason** | **str** | The reason for the contract being spam | 
**report_type** | **str** | This can be spam or not_spam | 
**contract_type** | **str** | This can be ERC20, or NFT | 

## Example

```python
from moralis_evm.models.contracts_review_item import ContractsReviewItem

# TODO update the JSON string below
json = "{}"
# create an instance of ContractsReviewItem from a JSON string
contracts_review_item_instance = ContractsReviewItem.from_json(json)
# print the JSON string representation of the object
print(ContractsReviewItem.to_json())

# convert the object into a dict
contracts_review_item_dict = contracts_review_item_instance.to_dict()
# create an instance of ContractsReviewItem from a dict
contracts_review_item_from_dict = ContractsReviewItem.from_dict(contracts_review_item_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


