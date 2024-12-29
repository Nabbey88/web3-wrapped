# GetPairReserves200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**reserve0** | **str** |  | [optional] 
**reserve1** | **str** |  | [optional] 

## Example

```python
from moralis_evm.models.get_pair_reserves200_response import GetPairReserves200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetPairReserves200Response from a JSON string
get_pair_reserves200_response_instance = GetPairReserves200Response.from_json(json)
# print the JSON string representation of the object
print(GetPairReserves200Response.to_json())

# convert the object into a dict
get_pair_reserves200_response_dict = get_pair_reserves200_response_instance.to_dict()
# create an instance of GetPairReserves200Response from a dict
get_pair_reserves200_response_from_dict = GetPairReserves200Response.from_dict(get_pair_reserves200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


