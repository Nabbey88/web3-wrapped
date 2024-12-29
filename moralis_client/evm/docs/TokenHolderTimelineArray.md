# TokenHolderTimelineArray


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**timestamp** | **str** | Timestamp of the holder change ISO 8601 format | 
**total_holders** | **int** | The total holders of the token | 
**net_holder_change** | **int** | The net holder change | 
**holder_percent_change** | **int** | The holder percentage change | 
**new_holders_by_acquisition** | [**TokenHolderSummaryHolderByAcquisition**](.md) |  | [optional] 
**holders_in** | [**List[TokenHolderCategory]**](TokenHolderCategory.md) | The holders in by category | 
**holders_out** | [**List[TokenHolderCategory]**](TokenHolderCategory.md) | The holders in by category | 

## Example

```python
from moralis_evm.models.token_holder_timeline_array import TokenHolderTimelineArray

# TODO update the JSON string below
json = "{}"
# create an instance of TokenHolderTimelineArray from a JSON string
token_holder_timeline_array_instance = TokenHolderTimelineArray.from_json(json)
# print the JSON string representation of the object
print(TokenHolderTimelineArray.to_json())

# convert the object into a dict
token_holder_timeline_array_dict = token_holder_timeline_array_instance.to_dict()
# create an instance of TokenHolderTimelineArray from a dict
token_holder_timeline_array_from_dict = TokenHolderTimelineArray.from_dict(token_holder_timeline_array_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


