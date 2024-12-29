# WalletHistory


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**page** | **int** | The current page of the result | 
**page_size** | **int** | The number of results per page | 
**cursor** | **str** | The cursor to get to the next page | 
**result** | [**List[WalletHistoryTransaction]**](WalletHistoryTransaction.md) |  | 

## Example

```python
from moralis_evm.models.wallet_history import WalletHistory

# TODO update the JSON string below
json = "{}"
# create an instance of WalletHistory from a JSON string
wallet_history_instance = WalletHistory.from_json(json)
# print the JSON string representation of the object
print(WalletHistory.to_json())

# convert the object into a dict
wallet_history_dict = wallet_history_instance.to_dict()
# create an instance of WalletHistory from a dict
wallet_history_from_dict = WalletHistory.from_dict(wallet_history_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


