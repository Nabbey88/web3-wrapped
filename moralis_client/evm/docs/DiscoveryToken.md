# DiscoveryToken


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**chain_id** | **str** | The chain id of the token | 
**token_address** | **str** | The address of the token | 
**token_name** | **str** | The name of the token contract | 
**token_symbol** | **str** | The symbol of the token | 
**token_logo** | **str** | The logo of the token | 
**block_number** | **float** | The block number of token when it was minted | 
**block_timestamp** | **str** | The block timestamp of token when it was minted | 
**links** | [**DiscoveryTokenLinks**](DiscoveryTokenLinks.md) |  | 
**rating** | **float** | The rating of token by moralis money community members | 
**total_number_of_rating** | **float** | The total number of moralis money community members that have rated the token | 
**total_liquidity_locked_in_percent** | **float** | The total amount of liquidity that is locked | 
**total_supply_locked_in_percent** | **float** | The total amount of supply that is locked | 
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
from moralis_evm.models.discovery_token import DiscoveryToken

# TODO update the JSON string below
json = "{}"
# create an instance of DiscoveryToken from a JSON string
discovery_token_instance = DiscoveryToken.from_json(json)
# print the JSON string representation of the object
print(DiscoveryToken.to_json())

# convert the object into a dict
discovery_token_dict = discovery_token_instance.to_dict()
# create an instance of DiscoveryToken from a dict
discovery_token_from_dict = DiscoveryToken.from_dict(discovery_token_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


