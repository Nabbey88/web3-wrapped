# GetDefiPositionsByProtocol200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**protocol_name** | **str** | The name of the protocol | [optional] 
**protocol_id** | **str** | The id of the protocol | [optional] 
**protocol_url** | **str** | The url of the protocol | [optional] 
**protocol_logo** | **str** | The logo of the protocol | [optional] 
**total_usd_value** | **float** |  | [optional] 
**total_unclaimed_usd_value** | **float** |  | [optional] 
**positions** | [**List[DefiProtocolPosition]**](DefiProtocolPosition.md) |  | [optional] 

## Example

```python
from moralis_evm.models.get_defi_positions_by_protocol200_response import GetDefiPositionsByProtocol200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetDefiPositionsByProtocol200Response from a JSON string
get_defi_positions_by_protocol200_response_instance = GetDefiPositionsByProtocol200Response.from_json(json)
# print the JSON string representation of the object
print(GetDefiPositionsByProtocol200Response.to_json())

# convert the object into a dict
get_defi_positions_by_protocol200_response_dict = get_defi_positions_by_protocol200_response_instance.to_dict()
# create an instance of GetDefiPositionsByProtocol200Response from a dict
get_defi_positions_by_protocol200_response_from_dict = GetDefiPositionsByProtocol200Response.from_dict(get_defi_positions_by_protocol200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


