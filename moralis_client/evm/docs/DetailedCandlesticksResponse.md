# DetailedCandlesticksResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cursor** | **str** | The cursor to get to the next page | 
**page** | **int** | The current page of the result | 
**timeframe** | **str** | The timeframe | 
**currency** | **str** | The currency | 
**token_address** | **str** | The token address | [optional] 
**token_name** | **str** | The token name | [optional] 
**token_symbol** | **str** | The token symbol | [optional] 
**token_logo** | **str** | The token image | [optional] 
**pair_created** | **str** | The time when the pair was created | [optional] 
**pair_label** | **str** | The pair label | [optional] 
**pair_address** | **str** | The pair address | 
**exchange** | **str** | The exchange name | [optional] 
**exchange_address** | **str** | The exchange address | [optional] 
**exchange_logo** | **str** | The exchange logo | [optional] 
**exchange_url** | **str** | The exchange url | [optional] 
**current_usd_price** | **str** | The current usd price | [optional] 
**current_native_price** | **str** | The current native price | [optional] 
**total_liquidity_usd** | **str** | The total liquidity in usd | [optional] 
**price_percent_change** | [**CandleSummary**](.md) |  | [optional] 
**liquidity_percent_change** | [**CandleSummary**](.md) |  | [optional] 
**buys** | [**CandleSummary**](.md) |  | [optional] 
**sells** | [**CandleSummary**](.md) |  | [optional] 
**total_volume** | [**CandleSummary**](.md) |  | [optional] 
**buy_volume** | [**CandleSummary**](.md) |  | [optional] 
**sell_volume** | [**CandleSummary**](.md) |  | [optional] 
**result** | [**List[Ohlcv]**](Ohlcv.md) |  | 

## Example

```python
from moralis_evm.models.detailed_candlesticks_response import DetailedCandlesticksResponse

# TODO update the JSON string below
json = "{}"
# create an instance of DetailedCandlesticksResponse from a JSON string
detailed_candlesticks_response_instance = DetailedCandlesticksResponse.from_json(json)
# print the JSON string representation of the object
print(DetailedCandlesticksResponse.to_json())

# convert the object into a dict
detailed_candlesticks_response_dict = detailed_candlesticks_response_instance.to_dict()
# create an instance of DetailedCandlesticksResponse from a dict
detailed_candlesticks_response_from_dict = DetailedCandlesticksResponse.from_dict(detailed_candlesticks_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


