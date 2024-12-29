# WalletTopProfitableWalletPerTokenResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The name of the token contract | 
**symbol** | **str** | The symbol of the NFT contract | 
**decimals** | **int** | The number of decimals on the token | 
**logo** | **str** | The logo of the token | 
**possible_spam** | **bool** | Indicates if a contract is possibly a spam contract | 
**result** | [**List[TopProfitableWalletPerTokenResponse]**](TopProfitableWalletPerTokenResponse.md) | List of top profitable wallets per token. | 

## Example

```python
from moralis_evm.models.wallet_top_profitable_wallet_per_token_response import WalletTopProfitableWalletPerTokenResponse

# TODO update the JSON string below
json = "{}"
# create an instance of WalletTopProfitableWalletPerTokenResponse from a JSON string
wallet_top_profitable_wallet_per_token_response_instance = WalletTopProfitableWalletPerTokenResponse.from_json(json)
# print the JSON string representation of the object
print(WalletTopProfitableWalletPerTokenResponse.to_json())

# convert the object into a dict
wallet_top_profitable_wallet_per_token_response_dict = wallet_top_profitable_wallet_per_token_response_instance.to_dict()
# create an instance of WalletTopProfitableWalletPerTokenResponse from a dict
wallet_top_profitable_wallet_per_token_response_from_dict = WalletTopProfitableWalletPerTokenResponse.from_dict(wallet_top_profitable_wallet_per_token_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


