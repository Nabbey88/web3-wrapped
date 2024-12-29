# ContractFloorPrice


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**address** | **str** | The address of the NFT contract | 
**floor_price** | **str** | The floor price of the contract | [optional] 
**floor_price_usd** | **str** | The floor price of the contract in USD | [optional] 
**currency** | **str** | The currency of the floor price | [optional] 
**marketplace** | [**Marketplace**](Marketplace.md) |  | [optional] 
**last_updated** | **str** | The timestamp of when the floor price was last updated | 

## Example

```python
from moralis_evm.models.contract_floor_price import ContractFloorPrice

# TODO update the JSON string below
json = "{}"
# create an instance of ContractFloorPrice from a JSON string
contract_floor_price_instance = ContractFloorPrice.from_json(json)
# print the JSON string representation of the object
print(ContractFloorPrice.to_json())

# convert the object into a dict
contract_floor_price_dict = contract_floor_price_instance.to_dict()
# create an instance of ContractFloorPrice from a dict
contract_floor_price_from_dict = ContractFloorPrice.from_dict(contract_floor_price_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


