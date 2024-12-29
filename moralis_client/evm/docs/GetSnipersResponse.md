# GetSnipersResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**transaction_hash** | **str** |  | 
**block_timestamp** | **str** |  | 
**block_number** | **float** |  | 
**result** | [**List[GetSnipersResult]**](GetSnipersResult.md) |  | 

## Example

```python
from moralis_evm.models.get_snipers_response import GetSnipersResponse

# TODO update the JSON string below
json = "{}"
# create an instance of GetSnipersResponse from a JSON string
get_snipers_response_instance = GetSnipersResponse.from_json(json)
# print the JSON string representation of the object
print(GetSnipersResponse.to_json())

# convert the object into a dict
get_snipers_response_dict = get_snipers_response_instance.to_dict()
# create an instance of GetSnipersResponse from a dict
get_snipers_response_from_dict = GetSnipersResponse.from_dict(get_snipers_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


