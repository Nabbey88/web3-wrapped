# WalletActiveChain


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**chain** | **str** | The chain name | 
**chain_id** | **str** | The chain id | 
**first_transaction** | [**TransactionTimestamp**](TransactionTimestamp.md) |  | [optional] 
**last_transaction** | [**TransactionTimestamp**](TransactionTimestamp.md) |  | [optional] 

## Example

```python
from moralis_evm.models.wallet_active_chain import WalletActiveChain

# TODO update the JSON string below
json = "{}"
# create an instance of WalletActiveChain from a JSON string
wallet_active_chain_instance = WalletActiveChain.from_json(json)
# print the JSON string representation of the object
print(WalletActiveChain.to_json())

# convert the object into a dict
wallet_active_chain_dict = wallet_active_chain_instance.to_dict()
# create an instance of WalletActiveChain from a dict
wallet_active_chain_from_dict = WalletActiveChain.from_dict(wallet_active_chain_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


