# BasicModelCollection


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**page** | **int** | The current page of the result | [optional] 
**page_size** | **int** | The number of results per page | [optional] 
**result** | [**List[BasicModel]**](BasicModel.md) |  | 

## Example

```python
from moralis_evm.models.basic_model_collection import BasicModelCollection

# TODO update the JSON string below
json = "{}"
# create an instance of BasicModelCollection from a JSON string
basic_model_collection_instance = BasicModelCollection.from_json(json)
# print the JSON string representation of the object
print(BasicModelCollection.to_json())

# convert the object into a dict
basic_model_collection_dict = basic_model_collection_instance.to_dict()
# create an instance of BasicModelCollection from a dict
basic_model_collection_from_dict = BasicModelCollection.from_dict(basic_model_collection_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


