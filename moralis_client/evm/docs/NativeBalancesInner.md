# NativeBalancesInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**chain** | **str** | The chain | 
**chain_id** | **str** | The chain id | 
**total_balance** | **str** | The total balances for all the walttes | 
**block_number** | **str** | The block Number | 
**block_timestamp** | **str** | The block timestamp | 
**total_balance_formatted** | **str** | The total balances for all the walttes formatted | 
**wallet_balances** | [**List[NativeBalancesInnerWalletBalancesInner]**](NativeBalancesInnerWalletBalancesInner.md) |  | 

## Example

```python
from moralis_evm.models.native_balances_inner import NativeBalancesInner

# TODO update the JSON string below
json = "{}"
# create an instance of NativeBalancesInner from a JSON string
native_balances_inner_instance = NativeBalancesInner.from_json(json)
# print the JSON string representation of the object
print(NativeBalancesInner.to_json())

# convert the object into a dict
native_balances_inner_dict = native_balances_inner_instance.to_dict()
# create an instance of NativeBalancesInner from a dict
native_balances_inner_from_dict = NativeBalancesInner.from_dict(native_balances_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


