# SwapsByPairAddressResult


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
**base_token_amount** | **str** |  | 
**quote_token_amount** | **str** |  | 
**base_token_price_usd** | **float** |  | 
**quote_token_price_usd** | **float** |  | 
**base_quote_price** | **str** |  | 
**total_value_usd** | **float** |  | 

## Example

```python
from moralis_evm.models.swaps_by_pair_address_result import SwapsByPairAddressResult

# TODO update the JSON string below
json = "{}"
# create an instance of SwapsByPairAddressResult from a JSON string
swaps_by_pair_address_result_instance = SwapsByPairAddressResult.from_json(json)
# print the JSON string representation of the object
print(SwapsByPairAddressResult.to_json())

# convert the object into a dict
swaps_by_pair_address_result_dict = swaps_by_pair_address_result_instance.to_dict()
# create an instance of SwapsByPairAddressResult from a dict
swaps_by_pair_address_result_from_dict = SwapsByPairAddressResult.from_dict(swaps_by_pair_address_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


