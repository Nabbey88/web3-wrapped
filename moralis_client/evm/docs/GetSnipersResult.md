# GetSnipersResult


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**wallet_address** | **str** |  | 
**total_tokens_sniped** | **float** |  | 
**total_sniped_usd** | **float** |  | 
**realized_profit_usd** | **float** |  | 
**sniped_transactions** | [**List[GetSnipersTransactions]**](GetSnipersTransactions.md) |  | [optional] 
**sell_transactions** | [**List[GetSnipersTransactions]**](GetSnipersTransactions.md) |  | [optional] 

## Example

```python
from moralis_evm.models.get_snipers_result import GetSnipersResult

# TODO update the JSON string below
json = "{}"
# create an instance of GetSnipersResult from a JSON string
get_snipers_result_instance = GetSnipersResult.from_json(json)
# print the JSON string representation of the object
print(GetSnipersResult.to_json())

# convert the object into a dict
get_snipers_result_dict = get_snipers_result_instance.to_dict()
# create an instance of GetSnipersResult from a dict
get_snipers_result_from_dict = GetSnipersResult.from_dict(get_snipers_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


