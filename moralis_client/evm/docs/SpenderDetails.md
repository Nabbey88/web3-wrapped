# SpenderDetails


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**address** | **str** |  | [optional] 
**address_label** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**symbol** | **str** |  | [optional] 
**logo** | **str** |  | [optional] 
**entity** | **str** |  | [optional] 
**entity_logo** | **str** |  | [optional] 

## Example

```python
from moralis_evm.models.spender_details import SpenderDetails

# TODO update the JSON string below
json = "{}"
# create an instance of SpenderDetails from a JSON string
spender_details_instance = SpenderDetails.from_json(json)
# print the JSON string representation of the object
print(SpenderDetails.to_json())

# convert the object into a dict
spender_details_dict = spender_details_instance.to_dict()
# create an instance of SpenderDetails from a dict
spender_details_from_dict = SpenderDetails.from_dict(spender_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


