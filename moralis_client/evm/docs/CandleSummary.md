# CandleSummary


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_5min** | **float** |  | [optional] 
**var_1h** | **float** |  | [optional] 
**var_4h** | **float** |  | [optional] 
**var_24h** | **float** |  | [optional] 

## Example

```python
from moralis_evm.models.candle_summary import CandleSummary

# TODO update the JSON string below
json = "{}"
# create an instance of CandleSummary from a JSON string
candle_summary_instance = CandleSummary.from_json(json)
# print the JSON string representation of the object
print(CandleSummary.to_json())

# convert the object into a dict
candle_summary_dict = candle_summary_instance.to_dict()
# create an instance of CandleSummary from a dict
candle_summary_from_dict = CandleSummary.from_dict(candle_summary_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


