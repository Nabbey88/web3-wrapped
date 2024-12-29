# TokenSupportedPairsResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**pairs** | [**List[SupportedPairInfo]**](SupportedPairInfo.md) |  | [optional] 
**cursor** | **str** | The cursor to get to the next page | 
**page_size** | **int** | The number of results per page | 
**page** | **int** | The current page of the result | 

## Example

```python
from moralis_evm.models.token_supported_pairs_response import TokenSupportedPairsResponse

# TODO update the JSON string below
json = "{}"
# create an instance of TokenSupportedPairsResponse from a JSON string
token_supported_pairs_response_instance = TokenSupportedPairsResponse.from_json(json)
# print the JSON string representation of the object
print(TokenSupportedPairsResponse.to_json())

# convert the object into a dict
token_supported_pairs_response_dict = token_supported_pairs_response_instance.to_dict()
# create an instance of TokenSupportedPairsResponse from a dict
token_supported_pairs_response_from_dict = TokenSupportedPairsResponse.from_dict(token_supported_pairs_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


