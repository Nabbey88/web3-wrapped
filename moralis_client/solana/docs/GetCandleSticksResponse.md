# GetCandleSticksResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cursor** | **str** | The cursor to the next page | [optional] 
**page** | **float** | The page number | 
**pair_address** | **str** | The pair address | 
**token_address** | **str** | The token address | 
**timeframe** | **str** | The interval of the candle stick | 
**currency** | **str** | The currency format | [default to 'usd']
**result** | [**List[Ohlcv]**](Ohlcv.md) | An array of candlesticks | [optional] 

## Example

```python
from moralis_solana.models.get_candle_sticks_response import GetCandleSticksResponse

# TODO update the JSON string below
json = "{}"
# create an instance of GetCandleSticksResponse from a JSON string
get_candle_sticks_response_instance = GetCandleSticksResponse.from_json(json)
# print the JSON string representation of the object
print(GetCandleSticksResponse.to_json())

# convert the object into a dict
get_candle_sticks_response_dict = get_candle_sticks_response_instance.to_dict()
# create an instance of GetCandleSticksResponse from a dict
get_candle_sticks_response_from_dict = GetCandleSticksResponse.from_dict(get_candle_sticks_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


