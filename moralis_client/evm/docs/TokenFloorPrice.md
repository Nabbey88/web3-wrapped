# TokenFloorPrice


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**address** | **str** | The address of the NFT contract | 
**token_id** | **str** | The token ID of the NFT | 
**floor_price** | **str** | The floor price of the contract | [optional] 
**floor_price_usd** | **str** | The floor price of the contract in USD | [optional] 
**currency** | **str** | The currency of the floor price | [optional] 
**marketplace** | [**Marketplace**](Marketplace.md) |  | [optional] 
**last_updated** | **str** | The timestamp of when the floor price was last updated | [optional] 

## Example

```python
from moralis_evm.models.token_floor_price import TokenFloorPrice

# TODO update the JSON string below
json = "{}"
# create an instance of TokenFloorPrice from a JSON string
token_floor_price_instance = TokenFloorPrice.from_json(json)
# print the JSON string representation of the object
print(TokenFloorPrice.to_json())

# convert the object into a dict
token_floor_price_dict = token_floor_price_instance.to_dict()
# create an instance of TokenFloorPrice from a dict
token_floor_price_from_dict = TokenFloorPrice.from_dict(token_floor_price_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


