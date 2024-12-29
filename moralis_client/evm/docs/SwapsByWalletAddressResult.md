# SwapsByWalletAddressResult


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**transaction_hash** | **str** |  | 
**transaction_index** | **int** |  | 
**transaction_type** | **str** |  | 
**block_timestamp** | **str** |  | 
**block_number** | **float** |  | 
**sub_category** | **str** |  | 
**wallet_address** | **str** |  | 
**wallet_address_label** | **str** |  | 
**entity** | **str** |  | 
**entity_logo** | **str** |  | 
**pair_address** | **str** |  | 
**pair_label** | **str** |  | 
**exchange_address** | **str** |  | 
**exchange_name** | **str** |  | 
**exchange_logo** | **str** |  | 
**bought** | [**TokenTransactionTokenMetadata**](TokenTransactionTokenMetadata.md) |  | 
**sold** | [**TokenTransactionTokenMetadata**](TokenTransactionTokenMetadata.md) |  | 
**base_quote_price** | **str** |  | 
**total_value_usd** | **float** |  | 

## Example

```python
from moralis_evm.models.swaps_by_wallet_address_result import SwapsByWalletAddressResult

# TODO update the JSON string below
json = "{}"
# create an instance of SwapsByWalletAddressResult from a JSON string
swaps_by_wallet_address_result_instance = SwapsByWalletAddressResult.from_json(json)
# print the JSON string representation of the object
print(SwapsByWalletAddressResult.to_json())

# convert the object into a dict
swaps_by_wallet_address_result_dict = swaps_by_wallet_address_result_instance.to_dict()
# create an instance of SwapsByWalletAddressResult from a dict
swaps_by_wallet_address_result_from_dict = SwapsByWalletAddressResult.from_dict(swaps_by_wallet_address_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


