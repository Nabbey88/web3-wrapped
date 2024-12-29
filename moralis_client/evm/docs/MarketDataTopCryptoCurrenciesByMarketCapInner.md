# MarketDataTopCryptoCurrenciesByMarketCapInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**symbol** | **str** | The symbol of the token | 
**name** | **str** | The name of the token | 
**logo** | **str** | The logo of the token | 
**circulating_supply** | **str** | The circulating supply | 
**total_supply** | **str** | The total supply | 
**max_supply** | **str** | The max supply | 
**market_cap_usd** | **str** | The market cap in USD | 
**market_cap_rank** | **str** | The market cap rank | 
**market_cap_24hr_change** | **str** | The market cap 24h change | 
**market_cap_24hr_percent_change** | **str** | The market cap 24h percent change | 
**total_volume** | **str** | The total volume | 
**usd_price** | **str** | The price in USD | [optional] 
**usd_price_24hr_high** | **str** | The price 24h high | 
**usd_price_24hr_low** | **str** | The price 24h low | 
**usd_price_24hr_change** | **str** | The price 24h change | 
**usd_price_24hr_percent_change** | **str** | The price 24h percent change | 
**usd_price_ath** | **str** | The price ath | 
**ath_percent_change** | **str** | The ath percent change | 
**ath_date** | **str** | The ath date | 
**usd_price_1hr_percent_change** | **str** | The price 1h percent change | [optional] 
**usd_price_7d_percent_change** | **str** | The price 7d percent change | [optional] 
**usd_price_30d_percent_change** | **str** | The price 30d percent change | [optional] 

## Example

```python
from moralis_evm.models.market_data_top_crypto_currencies_by_market_cap_inner import MarketDataTopCryptoCurrenciesByMarketCapInner

# TODO update the JSON string below
json = "{}"
# create an instance of MarketDataTopCryptoCurrenciesByMarketCapInner from a JSON string
market_data_top_crypto_currencies_by_market_cap_inner_instance = MarketDataTopCryptoCurrenciesByMarketCapInner.from_json(json)
# print the JSON string representation of the object
print(MarketDataTopCryptoCurrenciesByMarketCapInner.to_json())

# convert the object into a dict
market_data_top_crypto_currencies_by_market_cap_inner_dict = market_data_top_crypto_currencies_by_market_cap_inner_instance.to_dict()
# create an instance of MarketDataTopCryptoCurrenciesByMarketCapInner from a dict
market_data_top_crypto_currencies_by_market_cap_inner_from_dict = MarketDataTopCryptoCurrenciesByMarketCapInner.from_dict(market_data_top_crypto_currencies_by_market_cap_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


