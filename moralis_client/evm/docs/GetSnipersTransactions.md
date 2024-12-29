# GetSnipersTransactions


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**transaction_hash** | **str** |  | 
**blocks_after_creation** | **int** |  | 
**transaction_timestamp** | **float** |  | 

## Example

```python
from moralis_evm.models.get_snipers_transactions import GetSnipersTransactions

# TODO update the JSON string below
json = "{}"
# create an instance of GetSnipersTransactions from a JSON string
get_snipers_transactions_instance = GetSnipersTransactions.from_json(json)
# print the JSON string representation of the object
print(GetSnipersTransactions.to_json())

# convert the object into a dict
get_snipers_transactions_dict = get_snipers_transactions_instance.to_dict()
# create an instance of GetSnipersTransactions from a dict
get_snipers_transactions_from_dict = GetSnipersTransactions.from_dict(get_snipers_transactions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


