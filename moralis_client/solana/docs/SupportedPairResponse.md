# SupportedPairResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**cursor** | **str** |  | 
**page_size** | **float** |  | 
**page** | **float** |  | 
**pairs** | [**List[SupportedPairInfo]**](SupportedPairInfo.md) |  | 

## Example

```python
from moralis_solana.models.supported_pair_response import SupportedPairResponse

# TODO update the JSON string below
json = "{}"
# create an instance of SupportedPairResponse from a JSON string
supported_pair_response_instance = SupportedPairResponse.from_json(json)
# print the JSON string representation of the object
print(SupportedPairResponse.to_json())

# convert the object into a dict
supported_pair_response_dict = supported_pair_response_instance.to_dict()
# create an instance of SupportedPairResponse from a dict
supported_pair_response_from_dict = SupportedPairResponse.from_dict(supported_pair_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


