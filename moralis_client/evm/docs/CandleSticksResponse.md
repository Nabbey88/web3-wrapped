# CandleSticksResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cursor** | **str** | The cursor to get to the next page | 
**page** | **int** | The current page of the result | 
**pair_address** | **str** | The pair address | 
**token_address** | **str** | The token address | [optional] 
**timeframe** | **str** | The timeframe | 
**currency** | **str** | The currency | 
**result** | [**List[Ohlcv]**](Ohlcv.md) |  | 

## Example

```python
from moralis_evm.models.candle_sticks_response import CandleSticksResponse

# TODO update the JSON string below
json = "{}"
# create an instance of CandleSticksResponse from a JSON string
candle_sticks_response_instance = CandleSticksResponse.from_json(json)
# print the JSON string representation of the object
print(CandleSticksResponse.to_json())

# convert the object into a dict
candle_sticks_response_dict = candle_sticks_response_instance.to_dict()
# create an instance of CandleSticksResponse from a dict
candle_sticks_response_from_dict = CandleSticksResponse.from_dict(candle_sticks_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


