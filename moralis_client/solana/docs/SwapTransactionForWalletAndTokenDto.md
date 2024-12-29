# SwapTransactionForWalletAndTokenDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**transaction_hash** | **str** |  | 
**transaction_index** | **float** |  | 
**transaction_type** | **str** |  | 
**block_number** | **float** |  | 
**block_timestamp** | **str** |  | 
**sub_category** | **str** |  | 
**wallet_address** | **str** |  | 
**pair_address** | **str** |  | 
**pair_label** | **str** |  | 
**exchange_address** | **str** |  | 
**exchange_name** | **str** |  | 
**exchange_logo** | **str** |  | 
**base_token** | **str** |  | 
**quote_token** | **str** |  | 
**bought** | [**SwapTokenMetadataDto**](SwapTokenMetadataDto.md) |  | 
**sold** | [**SwapTokenMetadataDto**](SwapTokenMetadataDto.md) |  | 
**base_quote_price** | **str** |  | 
**total_value_usd** | **float** |  | 

## Example

```python
from moralis_solana.models.swap_transaction_for_wallet_and_token_dto import SwapTransactionForWalletAndTokenDto

# TODO update the JSON string below
json = "{}"
# create an instance of SwapTransactionForWalletAndTokenDto from a JSON string
swap_transaction_for_wallet_and_token_dto_instance = SwapTransactionForWalletAndTokenDto.from_json(json)
# print the JSON string representation of the object
print(SwapTransactionForWalletAndTokenDto.to_json())

# convert the object into a dict
swap_transaction_for_wallet_and_token_dto_dict = swap_transaction_for_wallet_and_token_dto_instance.to_dict()
# create an instance of SwapTransactionForWalletAndTokenDto from a dict
swap_transaction_for_wallet_and_token_dto_from_dict = SwapTransactionForWalletAndTokenDto.from_dict(swap_transaction_for_wallet_and_token_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


