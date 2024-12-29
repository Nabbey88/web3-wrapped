# EntitiesCollection


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**page** | **int** | The current page of the result | [optional] 
**page_size** | **int** | The number of results per page | [optional] 
**result** | [**List[EntityModel]**](EntityModel.md) |  | 

## Example

```python
from moralis_evm.models.entities_collection import EntitiesCollection

# TODO update the JSON string below
json = "{}"
# create an instance of EntitiesCollection from a JSON string
entities_collection_instance = EntitiesCollection.from_json(json)
# print the JSON string representation of the object
print(EntitiesCollection.to_json())

# convert the object into a dict
entities_collection_dict = entities_collection_instance.to_dict()
# create an instance of EntitiesCollection from a dict
entities_collection_from_dict = EntitiesCollection.from_dict(entities_collection_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


