# PairStatsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token_address** | **str** | The token address | 
**token_name** | **str** | The token name | 
**token_symbol** | **str** | The token symbol | 
**token_logo** | **str** | The token image | 
**pair_created** | **str** | The time when the pair was created | 
**pair_label** | **str** | The pair label | [optional] 
**pair_address** | **str** | The pair address | 
**exchange** | **str** | The exchange name | 
**exchange_address** | **str** | The exchange address | 
**exchange_logo** | **str** | The exchange logo | 
**exchange_url** | **str** | The exchange url | 
**current_usd_price** | **str** | The current usd price | 
**current_native_price** | **str** | The current native price | 
**total_liquidity_usd** | **str** | The total liquidity in usd | 
**price_percent_change** | [**CandleSummary**](.md) |  | [optional] 
**liquidity_percent_change** | [**CandleSummary**](.md) |  | [optional] 
**buys** | [**CandleSummary**](.md) |  | [optional] 
**sells** | [**CandleSummary**](.md) |  | [optional] 
**total_volume** | [**CandleSummary**](.md) |  | [optional] 
**buy_volume** | [**CandleSummary**](.md) |  | [optional] 
**sell_volume** | [**CandleSummary**](.md) |  | [optional] 
**buyers** | [**CandleSummary**](.md) |  | [optional] 
**sellers** | [**CandleSummary**](.md) |  | [optional] 

## Example

```python
from moralis_evm.models.pair_stats_response import PairStatsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of PairStatsResponse from a JSON string
pair_stats_response_instance = PairStatsResponse.from_json(json)
# print the JSON string representation of the object
print(PairStatsResponse.to_json())

# convert the object into a dict
pair_stats_response_dict = pair_stats_response_instance.to_dict()
# create an instance of PairStatsResponse from a dict
pair_stats_response_from_dict = PairStatsResponse.from_dict(pair_stats_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


