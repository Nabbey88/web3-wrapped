# ContractsReviewDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**contracts** | [**List[ContractsReviewItem]**](ContractsReviewItem.md) | The contracts to be reported | 

## Example

```python
from moralis_evm.models.contracts_review_dto import ContractsReviewDto

# TODO update the JSON string below
json = "{}"
# create an instance of ContractsReviewDto from a JSON string
contracts_review_dto_instance = ContractsReviewDto.from_json(json)
# print the JSON string representation of the object
print(ContractsReviewDto.to_json())

# convert the object into a dict
contracts_review_dto_dict = contracts_review_dto_instance.to_dict()
# create an instance of ContractsReviewDto from a dict
contracts_review_dto_from_dict = ContractsReviewDto.from_dict(contracts_review_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


