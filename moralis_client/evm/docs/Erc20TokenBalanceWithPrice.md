# Erc20TokenBalanceWithPrice


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token_address** | **str** | The address of the token contract | [optional] 
**name** | **str** | The name of the token | 
**symbol** | **str** | The symbol of the token | 
**logo** | **str** | The logo of the token | [optional] 
**thumbnail** | **str** | The thumbnail of the token logo | [optional] 
**decimals** | **int** | The number of decimals on the token | 
**balance** | **str** | The balance of the token | 
**possible_spam** | **bool** | Indicates if a contract is possibly a spam contract | 
**verified_contract** | **bool** | Indicates if a contract is verified | [optional] 
**usd_price** | **str** | USD price of the token | 
**usd_price_24hr_percent_change** | **str** | 24-hour percent change in USD price of the token | 
**usd_price_24hr_usd_change** | **str** | 24-hour change in USD price of the token | 
**usd_value_24hr_usd_change** | **str** | 24-hour change in USD value of the token based on the balance | [optional] 
**usd_value** | **float** | USD value of the token balance | 
**portfolio_percentage** | **float** | Percentage of the token in the entire portfolio | 
**balance_formatted** | **str** | Balance of the token in decimal format | 
**native_token** | **bool** | Indicates if the token is a native coin | 
**total_supply** | **str** | Total supply of the token | [optional] 
**total_supply_formatted** | **str** | Total supply of the token in decimal format | [optional] 
**percentage_relative_to_total_supply** | **float** | Percentage of the token in the total supply | [optional] 

## Example

```python
from moralis_evm.models.erc20_token_balance_with_price import Erc20TokenBalanceWithPrice

# TODO update the JSON string below
json = "{}"
# create an instance of Erc20TokenBalanceWithPrice from a JSON string
erc20_token_balance_with_price_instance = Erc20TokenBalanceWithPrice.from_json(json)
# print the JSON string representation of the object
print(Erc20TokenBalanceWithPrice.to_json())

# convert the object into a dict
erc20_token_balance_with_price_dict = erc20_token_balance_with_price_instance.to_dict()
# create an instance of Erc20TokenBalanceWithPrice from a dict
erc20_token_balance_with_price_from_dict = Erc20TokenBalanceWithPrice.from_dict(erc20_token_balance_with_price_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


