# GetWalletProfitabilitySummary200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total_count_of_trades** | **float** | Total count of trades executed by the wallet. | [optional] 
**total_trade_volume** | **str** | Total trade volume managed by the wallet. | [optional] 
**total_realized_profit_usd** | **str** | Total realized profit in USD for the wallet. | [optional] 
**total_realized_profit_percentage** | **float** | Total realized profit as a percentage. | [optional] 
**total_buys** | **float** | Total number of buy transactions. | [optional] 
**total_sells** | **float** | Total number of sell transactions. | [optional] 
**total_sold_volume_usd** | **str** | Total USD volume of tokens sold by the wallet. | [optional] 
**total_bought_volume_usd** | **str** | Total USD volume of tokens bought by the wallet. | [optional] 

## Example

```python
from moralis_evm.models.get_wallet_profitability_summary200_response import GetWalletProfitabilitySummary200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetWalletProfitabilitySummary200Response from a JSON string
get_wallet_profitability_summary200_response_instance = GetWalletProfitabilitySummary200Response.from_json(json)
# print the JSON string representation of the object
print(GetWalletProfitabilitySummary200Response.to_json())

# convert the object into a dict
get_wallet_profitability_summary200_response_dict = get_wallet_profitability_summary200_response_instance.to_dict()
# create an instance of GetWalletProfitabilitySummary200Response from a dict
get_wallet_profitability_summary200_response_from_dict = GetWalletProfitabilitySummary200Response.from_dict(get_wallet_profitability_summary200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


