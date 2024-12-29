# PairStats


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_5min** | **float** | The 5 minutes timeframe data | 
**var_1h** | **float** | The 1 hour timeframe data | 
**var_4h** | **float** | The 4 hours timeframe data | 
**var_24h** | **float** | The 24 hours timeframe data | 

## Example

```python
from moralis_solana.models.pair_stats import PairStats

# TODO update the JSON string below
json = "{}"
# create an instance of PairStats from a JSON string
pair_stats_instance = PairStats.from_json(json)
# print the JSON string representation of the object
print(PairStats.to_json())

# convert the object into a dict
pair_stats_dict = pair_stats_instance.to_dict()
# create an instance of PairStats from a dict
pair_stats_from_dict = PairStats.from_dict(pair_stats_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


