# WalletDefiProtocolPosition


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total_usd_value** | **float** | The total USD value of the wallet | 
**total_unclaimed_usd_value** | **float** | The total unclaimed USD value of the wallet | [optional] 
**positions** | [**List[DefiProtocolPosition]**](DefiProtocolPosition.md) |  | 

## Example

```python
from moralis_evm.models.wallet_defi_protocol_position import WalletDefiProtocolPosition

# TODO update the JSON string below
json = "{}"
# create an instance of WalletDefiProtocolPosition from a JSON string
wallet_defi_protocol_position_instance = WalletDefiProtocolPosition.from_json(json)
# print the JSON string representation of the object
print(WalletDefiProtocolPosition.to_json())

# convert the object into a dict
wallet_defi_protocol_position_dict = wallet_defi_protocol_position_instance.to_dict()
# create an instance of WalletDefiProtocolPosition from a dict
wallet_defi_protocol_position_from_dict = WalletDefiProtocolPosition.from_dict(wallet_defi_protocol_position_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


