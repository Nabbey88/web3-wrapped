# WalletStatTransactions

Transaction stats

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total** | **str** | The number of transactions sent by a wallet | 

## Example

```python
from moralis_evm.models.wallet_stat_transactions import WalletStatTransactions

# TODO update the JSON string below
json = "{}"
# create an instance of WalletStatTransactions from a JSON string
wallet_stat_transactions_instance = WalletStatTransactions.from_json(json)
# print the JSON string representation of the object
print(WalletStatTransactions.to_json())

# convert the object into a dict
wallet_stat_transactions_dict = wallet_stat_transactions_instance.to_dict()
# create an instance of WalletStatTransactions from a dict
wallet_stat_transactions_from_dict = WalletStatTransactions.from_dict(wallet_stat_transactions_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


