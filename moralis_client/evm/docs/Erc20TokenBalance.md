# Erc20TokenBalance


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token_address** | **str** | The address of the token contract | 
**name** | **str** | The name of the token contract | 
**symbol** | **str** | The symbol of the NFT contract | 
**logo** | **str** | The logo of the token | [optional] 
**thumbnail** | **str** | The thumbnail of the logo | [optional] 
**decimals** | **int** | The number of decimals on the token | 
**balance** | **str** | Timestamp of when the contract was last synced with the node | 
**possible_spam** | **bool** | Indicates if a contract is possibly a spam contract | 
**verified_contract** | **bool** | Indicates if a contract is verified | [optional] 

## Example

```python
from moralis_evm.models.erc20_token_balance import Erc20TokenBalance

# TODO update the JSON string below
json = "{}"
# create an instance of Erc20TokenBalance from a JSON string
erc20_token_balance_instance = Erc20TokenBalance.from_json(json)
# print the JSON string representation of the object
print(Erc20TokenBalance.to_json())

# convert the object into a dict
erc20_token_balance_dict = erc20_token_balance_instance.to_dict()
# create an instance of Erc20TokenBalance from a dict
erc20_token_balance_from_dict = Erc20TokenBalance.from_dict(erc20_token_balance_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


