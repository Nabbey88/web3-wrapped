# DefiPositionSummaryResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**protocol_name** | **str** | The name of the protocol | [optional] 
**protocol_id** | **str** | The id of the protocol | [optional] 
**protocol_url** | **str** | The url of the protocol | [optional] 
**protocol_logo** | **str** | The logo of the protocol | [optional] 
**position** | [**DefiProtocolPosition**](.md) |  | [optional] 

## Example

```python
from moralis_evm.models.defi_position_summary_response import DefiPositionSummaryResponse

# TODO update the JSON string below
json = "{}"
# create an instance of DefiPositionSummaryResponse from a JSON string
defi_position_summary_response_instance = DefiPositionSummaryResponse.from_json(json)
# print the JSON string representation of the object
print(DefiPositionSummaryResponse.to_json())

# convert the object into a dict
defi_position_summary_response_dict = defi_position_summary_response_instance.to_dict()
# create an instance of DefiPositionSummaryResponse from a dict
defi_position_summary_response_from_dict = DefiPositionSummaryResponse.from_dict(defi_position_summary_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


