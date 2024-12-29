# WalletStatTokenTransfers

Token transfer stats

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total** | **str** | The number of ERC20 token transfers of a wallet | 

## Example

```python
from moralis_evm.models.wallet_stat_token_transfers import WalletStatTokenTransfers

# TODO update the JSON string below
json = "{}"
# create an instance of WalletStatTokenTransfers from a JSON string
wallet_stat_token_transfers_instance = WalletStatTokenTransfers.from_json(json)
# print the JSON string representation of the object
print(WalletStatTokenTransfers.to_json())

# convert the object into a dict
wallet_stat_token_transfers_dict = wallet_stat_token_transfers_instance.to_dict()
# create an instance of WalletStatTokenTransfers from a dict
wallet_stat_token_transfers_from_dict = WalletStatTokenTransfers.from_dict(wallet_stat_token_transfers_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


