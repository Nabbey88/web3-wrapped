# TransactionCollection


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cursor** | **str** | The cursor to get to the next page | [optional] 
**page** | **int** | The current page of the result | [optional] 
**page_size** | **int** | The number of results per page | [optional] 
**result** | [**List[Transaction]**](Transaction.md) |  | 

## Example

```python
from moralis_evm.models.transaction_collection import TransactionCollection

# TODO update the JSON string below
json = "{}"
# create an instance of TransactionCollection from a JSON string
transaction_collection_instance = TransactionCollection.from_json(json)
# print the JSON string representation of the object
print(TransactionCollection.to_json())

# convert the object into a dict
transaction_collection_dict = transaction_collection_instance.to_dict()
# create an instance of TransactionCollection from a dict
transaction_collection_from_dict = TransactionCollection.from_dict(transaction_collection_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


