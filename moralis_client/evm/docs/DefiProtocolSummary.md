# DefiProtocolSummary


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**protocol_name** | **str** | The name of the protocol | [optional] 
**protocol_id** | **str** | The id of the protocol | [optional] 
**protocol_url** | **str** | The url of the protocol | [optional] 
**protocol_logo** | **str** | The logo of the protocol | [optional] 
**position** | [**DefiProtocolBalance**](.md) |  | [optional] 

## Example

```python
from moralis_evm.models.defi_protocol_summary import DefiProtocolSummary

# TODO update the JSON string below
json = "{}"
# create an instance of DefiProtocolSummary from a JSON string
defi_protocol_summary_instance = DefiProtocolSummary.from_json(json)
# print the JSON string representation of the object
print(DefiProtocolSummary.to_json())

# convert the object into a dict
defi_protocol_summary_dict = defi_protocol_summary_instance.to_dict()
# create an instance of DefiProtocolSummary from a dict
defi_protocol_summary_from_dict = DefiProtocolSummary.from_dict(defi_protocol_summary_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


