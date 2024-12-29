# SniperResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**wallet_address** | **str** |  | 
**total_tokens_sniped** | **float** |  | 
**total_sniped_usd** | **float** |  | 
**total_sniped_transactions** | **float** |  | 
**sniped_transactions** | [**List[SniperTransaction]**](SniperTransaction.md) |  | 
**total_tokens_sold** | **float** |  | 
**total_sold_usd** | **float** |  | 
**total_sell_transactions** | **float** |  | 
**sell_transactions** | [**List[SniperTransaction]**](SniperTransaction.md) |  | 
**current_balance** | **float** |  | 
**current_balance_usd_value** | **float** |  | 
**realized_profit_percentage** | **float** |  | 
**realized_profit_usd** | **float** |  | 

## Example

```python
from moralis_solana.models.sniper_response import SniperResponse

# TODO update the JSON string below
json = "{}"
# create an instance of SniperResponse from a JSON string
sniper_response_instance = SniperResponse.from_json(json)
# print the JSON string representation of the object
print(SniperResponse.to_json())

# convert the object into a dict
sniper_response_dict = sniper_response_instance.to_dict()
# create an instance of SniperResponse from a dict
sniper_response_from_dict = SniperResponse.from_dict(sniper_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


