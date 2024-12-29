# Erc20TokenOwner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**owner_address** | **str** | The address of the erc20 token owner | 
**owner_address_label** | **str** | The label of the owner_address | 
**balance** | **str** | The amount holding of the ERC20 token | 
**balance_formatted** | **str** | The amount holding of the ERC20 token in decimaal | 
**usd_value** | **str** | The USD value of the balance | 
**is_contract** | **bool** | Indicates if the token address is for a contract or not | 
**percentage_relative_to_total_supply** | **float** | The percentage of total supply held by the owner | 
**entity** | **str** | The owner address entity | [optional] 
**entity_logo** | **str** | The logo of the owner address entity | [optional] 

## Example

```python
from moralis_evm.models.erc20_token_owner import Erc20TokenOwner

# TODO update the JSON string below
json = "{}"
# create an instance of Erc20TokenOwner from a JSON string
erc20_token_owner_instance = Erc20TokenOwner.from_json(json)
# print the JSON string representation of the object
print(Erc20TokenOwner.to_json())

# convert the object into a dict
erc20_token_owner_dict = erc20_token_owner_instance.to_dict()
# create an instance of Erc20TokenOwner from a dict
erc20_token_owner_from_dict = Erc20TokenOwner.from_dict(erc20_token_owner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


