# SearchTokens200ResponseResultInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token_address** | **str** |  | [optional] 
**chain_id** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**symbol** | **str** |  | [optional] 
**block_number** | **int** |  | [optional] 
**block_timestamp** | **int** |  | [optional] 
**usd_price** | **float** |  | [optional] 
**market_cap** | **float** |  | [optional] 
**experienced_net_buyers** | [**SearchTokens200ResponseResultInnerExperiencedNetBuyers**](SearchTokens200ResponseResultInnerExperiencedNetBuyers.md) |  | [optional] 
**net_volume_usd** | [**SearchTokens200ResponseResultInnerNetVolumeUsd**](SearchTokens200ResponseResultInnerNetVolumeUsd.md) |  | [optional] 
**liquidity_change_usd** | [**SearchTokens200ResponseResultInnerLiquidityChangeUSD**](SearchTokens200ResponseResultInnerLiquidityChangeUSD.md) |  | [optional] 
**usd_price_percent_change** | [**SearchTokens200ResponseResultInnerUsdPricePercentChange**](SearchTokens200ResponseResultInnerUsdPricePercentChange.md) |  | [optional] 
**volume_usd** | [**SearchTokens200ResponseResultInnerVolumeUsd**](SearchTokens200ResponseResultInnerVolumeUsd.md) |  | [optional] 
**security_score** | **int** |  | [optional] 

## Example

```python
from moralis_evm.models.search_tokens200_response_result_inner import SearchTokens200ResponseResultInner

# TODO update the JSON string below
json = "{}"
# create an instance of SearchTokens200ResponseResultInner from a JSON string
search_tokens200_response_result_inner_instance = SearchTokens200ResponseResultInner.from_json(json)
# print the JSON string representation of the object
print(SearchTokens200ResponseResultInner.to_json())

# convert the object into a dict
search_tokens200_response_result_inner_dict = search_tokens200_response_result_inner_instance.to_dict()
# create an instance of SearchTokens200ResponseResultInner from a dict
search_tokens200_response_result_inner_from_dict = SearchTokens200ResponseResultInner.from_dict(search_tokens200_response_result_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


