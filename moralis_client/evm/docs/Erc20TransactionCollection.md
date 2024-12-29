# Erc20TransactionCollection


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**page** | **int** | The current page of the result | [optional] 
**page_size** | **int** | The number of results per page | [optional] 
**cursor** | **str** | The cursor to get to the next page | [optional] 
**result** | [**List[Erc20Transaction]**](Erc20Transaction.md) |  | 

## Example

```python
from moralis_evm.models.erc20_transaction_collection import Erc20TransactionCollection

# TODO update the JSON string below
json = "{}"
# create an instance of Erc20TransactionCollection from a JSON string
erc20_transaction_collection_instance = Erc20TransactionCollection.from_json(json)
# print the JSON string representation of the object
print(Erc20TransactionCollection.to_json())

# convert the object into a dict
erc20_transaction_collection_dict = erc20_transaction_collection_instance.to_dict()
# create an instance of Erc20TransactionCollection from a dict
erc20_transaction_collection_from_dict = Erc20TransactionCollection.from_dict(erc20_transaction_collection_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


