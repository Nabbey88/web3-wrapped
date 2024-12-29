# MarketDataTopNFTCollectionByMarketCapInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**rank** | **int** | The rank | 
**collection_title** | **str** | The collection title | 
**collection_image** | **str** | The collection image | 
**floor_price_usd** | **str** | The floor price in USD | 
**floor_price_24hr_percent_change** | **str** | The floor price 24hr percent change | 
**market_cap_usd** | **str** | The market cap in USD | 
**market_cap_24hr_percent_change** | **str** | The market cap 24hr percent change | 
**volume_usd** | **str** | The volume in USD | 
**volume_24hr_percent_change** | **str** | The volume 24hr percent change | 
**collection_address** | **str** | The collection address | 
**floor_price** | **str** | The floor price | [optional] 
**floor_price_usd_24hr_percent_change** | **str** | The floor price usd 24hr percent change | [optional] 

## Example

```python
from moralis_evm.models.market_data_top_nft_collection_by_market_cap_inner import MarketDataTopNFTCollectionByMarketCapInner

# TODO update the JSON string below
json = "{}"
# create an instance of MarketDataTopNFTCollectionByMarketCapInner from a JSON string
market_data_top_nft_collection_by_market_cap_inner_instance = MarketDataTopNFTCollectionByMarketCapInner.from_json(json)
# print the JSON string representation of the object
print(MarketDataTopNFTCollectionByMarketCapInner.to_json())

# convert the object into a dict
market_data_top_nft_collection_by_market_cap_inner_dict = market_data_top_nft_collection_by_market_cap_inner_instance.to_dict()
# create an instance of MarketDataTopNFTCollectionByMarketCapInner from a dict
market_data_top_nft_collection_by_market_cap_inner_from_dict = MarketDataTopNFTCollectionByMarketCapInner.from_dict(market_data_top_nft_collection_by_market_cap_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


