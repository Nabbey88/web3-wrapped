# WalletDefiSummary


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**active_protocols** | **float** | The number of active protocols | 
**total_positions** | **float** | The number of total positions | 
**total_usd_value** | **float** | The total USD value of the wallet | 
**total_unclaimed_usd_value** | **float** | The total unclaimed USD value of the wallet | [optional] 
**protocols** | [**List[DefiProtocolBalance]**](DefiProtocolBalance.md) |  | 

## Example

```python
from moralis_evm.models.wallet_defi_summary import WalletDefiSummary

# TODO update the JSON string below
json = "{}"
# create an instance of WalletDefiSummary from a JSON string
wallet_defi_summary_instance = WalletDefiSummary.from_json(json)
# print the JSON string representation of the object
print(WalletDefiSummary.to_json())

# convert the object into a dict
wallet_defi_summary_dict = wallet_defi_summary_instance.to_dict()
# create an instance of WalletDefiSummary from a dict
wallet_defi_summary_from_dict = WalletDefiSummary.from_dict(wallet_defi_summary_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


