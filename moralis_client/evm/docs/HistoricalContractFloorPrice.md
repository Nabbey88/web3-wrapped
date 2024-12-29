# HistoricalContractFloorPrice


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**floor_price** | **str** | The floor price of the contract | [optional] 
**floor_price_usd** | **str** | The floor price of the contract in USD | [optional] 
**currency** | **str** | The currency of the floor price | [optional] 
**marketplace** | **str** | The marketplace in which the floor price is present | [optional] 
**timestamp** | **str** | The timestamp of when the floor price was last updated | 

## Example

```python
from moralis_evm.models.historical_contract_floor_price import HistoricalContractFloorPrice

# TODO update the JSON string below
json = "{}"
# create an instance of HistoricalContractFloorPrice from a JSON string
historical_contract_floor_price_instance = HistoricalContractFloorPrice.from_json(json)
# print the JSON string representation of the object
print(HistoricalContractFloorPrice.to_json())

# convert the object into a dict
historical_contract_floor_price_dict = historical_contract_floor_price_instance.to_dict()
# create an instance of HistoricalContractFloorPrice from a dict
historical_contract_floor_price_from_dict = HistoricalContractFloorPrice.from_dict(historical_contract_floor_price_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


