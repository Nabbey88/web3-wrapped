# TokenHolderSummaryHolderChange


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_5min** | **float** | Net holder change in the last 5 minutes | 
**var_1h** | **float** | Net holder change in the last 1 hour | 
**var_6h** | **float** | Net holder change in the last 6 hour | 
**var_24h** | **float** | Net holder change in the last 24 hour | 

## Example

```python
from moralis_evm.models.token_holder_summary_holder_change import TokenHolderSummaryHolderChange

# TODO update the JSON string below
json = "{}"
# create an instance of TokenHolderSummaryHolderChange from a JSON string
token_holder_summary_holder_change_instance = TokenHolderSummaryHolderChange.from_json(json)
# print the JSON string representation of the object
print(TokenHolderSummaryHolderChange.to_json())

# convert the object into a dict
token_holder_summary_holder_change_dict = token_holder_summary_holder_change_instance.to_dict()
# create an instance of TokenHolderSummaryHolderChange from a dict
token_holder_summary_holder_change_from_dict = TokenHolderSummaryHolderChange.from_dict(token_holder_summary_holder_change_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


