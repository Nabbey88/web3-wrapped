# SwapTransaction


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**transaction_hash** | **str** |  | 
**transaction_type** | **str** |  | 
**transaction_index** | **float** |  | 
**sub_category** | **str** |  | 
**block_timestamp** | **str** |  | 
**block_number** | **float** |  | 
**wallet_address** | **str** |  | 
**base_token_amount** | **str** |  | 
**quote_token_amount** | **str** |  | 
**base_token_price_usd** | **float** |  | 
**quote_token_price_usd** | **float** |  | 
**base_quote_price** | **str** |  | 
**total_value_usd** | **float** |  | 

## Example

```python
from moralis_solana.models.swap_transaction import SwapTransaction

# TODO update the JSON string below
json = "{}"
# create an instance of SwapTransaction from a JSON string
swap_transaction_instance = SwapTransaction.from_json(json)
# print the JSON string representation of the object
print(SwapTransaction.to_json())

# convert the object into a dict
swap_transaction_dict = swap_transaction_instance.to_dict()
# create an instance of SwapTransaction from a dict
swap_transaction_from_dict = SwapTransaction.from_dict(swap_transaction_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


