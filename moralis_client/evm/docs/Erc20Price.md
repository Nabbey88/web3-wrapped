# Erc20Price


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token_name** | **str** | The name of the token | [optional] 
**token_symbol** | **str** | The symbol of the token | [optional] 
**token_logo** | **str** | The logo of the token | [optional] 
**token_decimals** | **str** | The number of decimals of the token | [optional] 
**native_price** | [**NativeErc20Price**](NativeErc20Price.md) |  | [optional] 
**usd_price** | **float** | The price in USD for the token | 
**usd_price_formatted** | **str** | The price in USD for the token in string format | [optional] 
**var_24hr_percent_change** | **str** | The 24hr percent change of the token | [optional] 
**exchange_address** | **str** | The address of the exchange used to calculate the price | [optional] 
**exchange_name** | **str** | The name of the exchange used to calculate the price | [optional] 
**token_address** | **str** | The address of the token | [optional] 
**to_block** | **str** | toBlock | [optional] 
**possible_spam** | **bool** | Indicates if a contract is possibly a spam contract | 
**verified_contract** | **bool** | Indicates if the contract is verified | 
**pair_address** | **str** | The address of the pair | [optional] 
**pair_total_liquidity_usd** | **str** | The total liquidity in USD of the pair | [optional] 

## Example

```python
from moralis_evm.models.erc20_price import Erc20Price

# TODO update the JSON string below
json = "{}"
# create an instance of Erc20Price from a JSON string
erc20_price_instance = Erc20Price.from_json(json)
# print the JSON string representation of the object
print(Erc20Price.to_json())

# convert the object into a dict
erc20_price_dict = erc20_price_instance.to_dict()
# create an instance of Erc20Price from a dict
erc20_price_from_dict = Erc20Price.from_dict(erc20_price_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


