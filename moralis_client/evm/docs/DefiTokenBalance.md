# DefiTokenBalance


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token_type** | **str** | The token type (supply/defi/borrow token) | 
**name** | **str** | The name of the token | 
**symbol** | **str** | The symbol of the token | 
**contract_address** | **str** | The contract address | 
**decimals** | **float** | The decimals of the token | 
**logo** | **str** | The logo of the token | [optional] 
**thumbnail** | **str** | The thumbnail of the token | [optional] 
**balance** | **str** | The balance of the token | 
**balance_formatted** | **str** | The balance of the token formatted | 
**usd_price** | **float** | The USD price of the token | [optional] 
**usd_value** | **float** | The USD value of the token | [optional] 

## Example

```python
from moralis_evm.models.defi_token_balance import DefiTokenBalance

# TODO update the JSON string below
json = "{}"
# create an instance of DefiTokenBalance from a JSON string
defi_token_balance_instance = DefiTokenBalance.from_json(json)
# print the JSON string representation of the object
print(DefiTokenBalance.to_json())

# convert the object into a dict
defi_token_balance_dict = defi_token_balance_instance.to_dict()
# create an instance of DefiTokenBalance from a dict
defi_token_balance_from_dict = DefiTokenBalance.from_dict(defi_token_balance_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


