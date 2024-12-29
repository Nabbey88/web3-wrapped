# WalletActiveChains


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**address** | **str** | The address of the wallet | 
**active_chains** | [**List[WalletActiveChain]**](WalletActiveChain.md) |  | 

## Example

```python
from moralis_evm.models.wallet_active_chains import WalletActiveChains

# TODO update the JSON string below
json = "{}"
# create an instance of WalletActiveChains from a JSON string
wallet_active_chains_instance = WalletActiveChains.from_json(json)
# print the JSON string representation of the object
print(WalletActiveChains.to_json())

# convert the object into a dict
wallet_active_chains_dict = wallet_active_chains_instance.to_dict()
# create an instance of WalletActiveChains from a dict
wallet_active_chains_from_dict = WalletActiveChains.from_dict(wallet_active_chains_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


