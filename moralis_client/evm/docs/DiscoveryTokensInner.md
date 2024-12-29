# DiscoveryTokensInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**chain_id** | **str** | The chain id of the token | 
**token_address** | **str** | The address of the token | 
**token_name** | **str** | The name of the token contract | 
**token_symbol** | **str** | The symbol of the token | 
**token_logo** | **str** | The logo of the token | 
**price_usd** | **float** | The price in USD for the token | 
**token_age_in_days** | **float** | The number of days since the token was created | 
**on_chain_strength_index** | **float** | The score of coin determined by various on chain metrics | 
**security_score** | **float** | The security score (0-100) given to the token based various parameters | 
**market_cap** | **float** | The market cap in USD | 
**fully_diluted_valuation** | **float** | The fully diluted valuation in USD | 
**twitter_followers** | **float** | The number of followers of the token on twitter | 
**holders_change** | [**TimeFrames**](TimeFrames.md) |  | 
**liquidity_change_usd** | [**TimeFrames**](TimeFrames.md) |  | 
**experienced_net_buyers_change** | [**TimeFrames**](TimeFrames.md) |  | 
**volume_change_usd** | [**TimeFrames**](TimeFrames.md) |  | 
**net_volume_change_usd** | [**TimeFrames**](TimeFrames.md) |  | 
**price_percent_change_usd** | [**TimeFrames**](TimeFrames.md) |  | 

## Example

```python
from moralis_evm.models.discovery_tokens_inner import DiscoveryTokensInner

# TODO update the JSON string below
json = "{}"
# create an instance of DiscoveryTokensInner from a JSON string
discovery_tokens_inner_instance = DiscoveryTokensInner.from_json(json)
# print the JSON string representation of the object
print(DiscoveryTokensInner.to_json())

# convert the object into a dict
discovery_tokens_inner_dict = discovery_tokens_inner_instance.to_dict()
# create an instance of DiscoveryTokensInner from a dict
discovery_tokens_inner_from_dict = DiscoveryTokensInner.from_dict(discovery_tokens_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


