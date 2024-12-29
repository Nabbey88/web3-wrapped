# GetPairStatsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token_address** | **str** | The token address | 
**token_name** | **str** | The token name | 
**token_symbol** | **str** | The token symbol | 
**token_logo** | **str** | The token logo | 
**pair_created** | **str** | The timestamp when pair is created | 
**pair_label** | **str** | The pair label | 
**pair_address** | **str** | The pair address | 
**exchange** | **str** | The exchange name | 
**exchange_address** | **str** | The exchange address | 
**exchange_logo** | **str** | The exchange logo | 
**exchange_url** | **str** | The exchange url | 
**current_usd_price** | **str** | The current usd price of the token | 
**current_native_price** | **str** | The current native price of the token | 
**total_liquidity_usd** | **str** | The total liquidity of the pair in USD | 
**price_percent_change** | [**PairStats**](PairStats.md) | The price percent change stats | 
**liquidity_percent_change** | [**PairStats**](PairStats.md) | The liquidity change stats | 
**buys** | [**PairStats**](PairStats.md) | The total buys stats | 
**sells** | [**PairStats**](PairStats.md) | The total sells stats | 
**total_volume** | [**PairStats**](PairStats.md) | The total volume stats | 
**buy_volume** | [**PairStats**](PairStats.md) | The total buy volume stats | 
**sell_volume** | [**PairStats**](PairStats.md) | The total sell volume stats | 
**buyers** | [**PairStats**](PairStats.md) | The total unique buyers stats | 
**sellers** | [**PairStats**](PairStats.md) | The total unique sellers stats | 

## Example

```python
from moralis_solana.models.get_pair_stats_response import GetPairStatsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of GetPairStatsResponse from a JSON string
get_pair_stats_response_instance = GetPairStatsResponse.from_json(json)
# print the JSON string representation of the object
print(GetPairStatsResponse.to_json())

# convert the object into a dict
get_pair_stats_response_dict = get_pair_stats_response_instance.to_dict()
# create an instance of GetPairStatsResponse from a dict
get_pair_stats_response_from_dict = GetPairStatsResponse.from_dict(get_pair_stats_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


