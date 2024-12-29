# SupportedPairStatsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total_liquidity_usd** | **float** |  | 
**total_active_pairs** | **float** |  | 
**total_active_dexes** | **float** |  | 
**total_swaps** | [**PairStats**](PairStats.md) |  | 
**total_volume** | [**PairStats**](PairStats.md) |  | 
**total_buy_volume** | [**PairStats**](PairStats.md) |  | 
**total_sell_volume** | [**PairStats**](PairStats.md) |  | 
**total_buyers** | [**PairStats**](PairStats.md) |  | 
**total_sellers** | [**PairStats**](PairStats.md) |  | 

## Example

```python
from moralis_solana.models.supported_pair_stats_response import SupportedPairStatsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of SupportedPairStatsResponse from a JSON string
supported_pair_stats_response_instance = SupportedPairStatsResponse.from_json(json)
# print the JSON string representation of the object
print(SupportedPairStatsResponse.to_json())

# convert the object into a dict
supported_pair_stats_response_dict = supported_pair_stats_response_instance.to_dict()
# create an instance of SupportedPairStatsResponse from a dict
supported_pair_stats_response_from_dict = SupportedPairStatsResponse.from_dict(supported_pair_stats_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


