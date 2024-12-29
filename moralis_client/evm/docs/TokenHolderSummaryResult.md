# TokenHolderSummaryResult


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**total_holders** | **float** | The total holders of the token | 
**top10_holders_supply** | **str** | How much of the supply is held by the top 10 holders | 
**top10_holders_supply_percent** | **float** | How much percent of the supply is held by the top 10 holders | 
**top50_holders_supply** | **str** | How much of the supply is held by the top 10 holders | 
**top50_holders_supply_percent** | **float** | How much percent of the supply is held by the top 10 holders | 
**top100_holders_supply** | **str** | How much of the supply is held by the top 10 holders | 
**top100_holders_supply_percent** | **float** | How much percent of the supply is held by the top 10 holders | 
**holder_change** | [**TokenHolderSummaryHolderChange**](.md) |  | 
**holders_by_acquisition** | [**TokenHolderSummaryHolderByAcquisition**](.md) |  | 

## Example

```python
from moralis_evm.models.token_holder_summary_result import TokenHolderSummaryResult

# TODO update the JSON string below
json = "{}"
# create an instance of TokenHolderSummaryResult from a JSON string
token_holder_summary_result_instance = TokenHolderSummaryResult.from_json(json)
# print the JSON string representation of the object
print(TokenHolderSummaryResult.to_json())

# convert the object into a dict
token_holder_summary_result_dict = token_holder_summary_result_instance.to_dict()
# create an instance of TokenHolderSummaryResult from a dict
token_holder_summary_result_from_dict = TokenHolderSummaryResult.from_dict(token_holder_summary_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


