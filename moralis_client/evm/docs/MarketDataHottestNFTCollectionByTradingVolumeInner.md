# MarketDataHottestNFTCollectionByTradingVolumeInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**rank** | **int** | The rank | 
**collection_title** | **str** | The collection title | 
**collection_image** | **str** | The collection image | 
**floor_price_usd** | **str** | The floor price in USD | 
**floor_price_24hr_percent_change** | **str** | The floor price 24hr percent change | 
**volume_usd** | **str** | The volume in USD | 
**volume_24hr_percent_change** | **str** | The volume 24hr percent change | 
**average_price_usd** | **str** | The average price in USD | [optional] 
**collection_address** | **str** | The collection address | 
**average_price** | **str** | The average price | [optional] 
**floor_price** | **str** | The floor price | [optional] 
**floor_price_usd_24hr_percent_change** | **str** | The floor price usd 24hr percent change | [optional] 
**floor_price_7d_percent_change** | **str** | The floor price 7d percent change | [optional] 
**floor_price_usd_7d_percent_change** | **str** | The floor price usd 7d percent change | [optional] 
**floor_price_30d_percent_change** | **str** | The floor price 30d percent change | [optional] 
**floor_price_usd_30d_percent_change** | **str** | The floor price usd 30d percent change | [optional] 

## Example

```python
from moralis_evm.models.market_data_hottest_nft_collection_by_trading_volume_inner import MarketDataHottestNFTCollectionByTradingVolumeInner

# TODO update the JSON string below
json = "{}"
# create an instance of MarketDataHottestNFTCollectionByTradingVolumeInner from a JSON string
market_data_hottest_nft_collection_by_trading_volume_inner_instance = MarketDataHottestNFTCollectionByTradingVolumeInner.from_json(json)
# print the JSON string representation of the object
print(MarketDataHottestNFTCollectionByTradingVolumeInner.to_json())

# convert the object into a dict
market_data_hottest_nft_collection_by_trading_volume_inner_dict = market_data_hottest_nft_collection_by_trading_volume_inner_instance.to_dict()
# create an instance of MarketDataHottestNFTCollectionByTradingVolumeInner from a dict
market_data_hottest_nft_collection_by_trading_volume_inner_from_dict = MarketDataHottestNFTCollectionByTradingVolumeInner.from_dict(market_data_hottest_nft_collection_by_trading_volume_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


