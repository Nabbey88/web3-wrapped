# TransactionCollectionVerbose


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cursor** | **str** | The cursor to get to the next page | [optional] 
**page** | **int** | The current page of the result | [optional] 
**page_size** | **int** | The number of results per page | [optional] 
**result** | [**List[BlockTransactionVerbose]**](BlockTransactionVerbose.md) |  | 

## Example

```python
from moralis_evm.models.transaction_collection_verbose import TransactionCollectionVerbose

# TODO update the JSON string below
json = "{}"
# create an instance of TransactionCollectionVerbose from a JSON string
transaction_collection_verbose_instance = TransactionCollectionVerbose.from_json(json)
# print the JSON string representation of the object
print(TransactionCollectionVerbose.to_json())

# convert the object into a dict
transaction_collection_verbose_dict = transaction_collection_verbose_instance.to_dict()
# create an instance of TransactionCollectionVerbose from a dict
transaction_collection_verbose_from_dict = TransactionCollectionVerbose.from_dict(transaction_collection_verbose_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


