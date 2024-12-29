# DefiPositionDetails


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**fee_tier** | **float** | The fee tier of the position | [optional] 
**range_tnd** | **float** | The range trend of the position | [optional] 
**reserves** | **List[str]** | The reserves of the position | [optional] 
**current_price** | **float** | The current price of the position | [optional] 
**is_in_range** | **bool** | Whether the position is in range | [optional] 
**price_upper** | **float** | The upper price of the range | [optional] 
**price_lower** | **float** | The lower price of the range | [optional] 
**price_label** | **str** | The price label | [optional] 
**liquidity** | **float** | The liquidity of the position | [optional] 
**range_start** | **float** | The start of the range | [optional] 
**pool_address** | **str** | The address of the pool | [optional] 
**position_key** | **str** | The key of the position | [optional] 
**nft_metadata** | **Dict[str, object]** | Metadata of the NFT | [optional] 
**asset_standard** | **str** | The standard of the asset | [optional] 
**apy** | **float** | The annual percentage yield | [optional] 
**is_debt** | **bool** | Whether the position is a debt | [optional] 
**is_variable_debt** | **bool** | Whether the position is a variable debt | [optional] 
**is_stable_debt** | **bool** | Whether the position is a stable debt | [optional] 
**shares** | **str** | The shares of the position | [optional] 
**reserve0** | **str** | The first reserve of the position | [optional] 
**reserve1** | **str** | The second reserve of the position | [optional] 
**factory** | **str** | The factory of the position | [optional] 
**pair** | **str** | The pair of the position | [optional] 
**share_of_pool** | **float** | The share of the pool | [optional] 
**no_price_available** | **bool** | Whether the price is available | [optional] 
**shares_in_strategy** | **str** | The shares in the strategy | [optional] 
**strategy_address** | **str** | The address of the strategy | [optional] 
**base_type** | **str** | The base type of the position | [optional] 
**health_factor** | **float** | The health factor of the position in percent | [optional] 
**is_enabled_collateral** | **bool** | Whether the supply position is enabled as collateral | [optional] 

## Example

```python
from moralis_evm.models.defi_position_details import DefiPositionDetails

# TODO update the JSON string below
json = "{}"
# create an instance of DefiPositionDetails from a JSON string
defi_position_details_instance = DefiPositionDetails.from_json(json)
# print the JSON string representation of the object
print(DefiPositionDetails.to_json())

# convert the object into a dict
defi_position_details_dict = defi_position_details_instance.to_dict()
# create an instance of DefiPositionDetails from a dict
defi_position_details_from_dict = DefiPositionDetails.from_dict(defi_position_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


