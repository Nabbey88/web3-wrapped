# BasicModel


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The name | [optional] 
**id** | **str** | The id | [optional] 

## Example

```python
from moralis_evm.models.basic_model import BasicModel

# TODO update the JSON string below
json = "{}"
# create an instance of BasicModel from a JSON string
basic_model_instance = BasicModel.from_json(json)
# print the JSON string representation of the object
print(BasicModel.to_json())

# convert the object into a dict
basic_model_dict = basic_model_instance.to_dict()
# create an instance of BasicModel from a dict
basic_model_from_dict = BasicModel.from_dict(basic_model_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


