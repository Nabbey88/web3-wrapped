# EndpointWeights


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**endpoint** | **str** | endpoint | 
**path** | **str** | The path to the endpoint | 
**rate_limit_cost** | **str** | The number of hits the request counts towards rate limiting | 
**price** | **str** | The number of compute units the request counts towards billing | 

## Example

```python
from moralis_evm.models.endpoint_weights import EndpointWeights

# TODO update the JSON string below
json = "{}"
# create an instance of EndpointWeights from a JSON string
endpoint_weights_instance = EndpointWeights.from_json(json)
# print the JSON string representation of the object
print(EndpointWeights.to_json())

# convert the object into a dict
endpoint_weights_dict = endpoint_weights_instance.to_dict()
# create an instance of EndpointWeights from a dict
endpoint_weights_from_dict = EndpointWeights.from_dict(endpoint_weights_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


