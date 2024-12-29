# TokenSupportedPairsStatsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total_liquidity_usd** | **str** |  | [optional] 
**total_active_pairs** | **str** |  | [optional] 
**total_active_dexes** | **str** |  | [optional] 

## Example

```python
from moralis_evm.models.token_supported_pairs_stats_response import TokenSupportedPairsStatsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of TokenSupportedPairsStatsResponse from a JSON string
token_supported_pairs_stats_response_instance = TokenSupportedPairsStatsResponse.from_json(json)
# print the JSON string representation of the object
print(TokenSupportedPairsStatsResponse.to_json())

# convert the object into a dict
token_supported_pairs_stats_response_dict = token_supported_pairs_stats_response_instance.to_dict()
# create an instance of TokenSupportedPairsStatsResponse from a dict
token_supported_pairs_stats_response_from_dict = TokenSupportedPairsStatsResponse.from_dict(token_supported_pairs_stats_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


