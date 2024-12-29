# SearchEntitiesResponseCollectionResult


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**entities** | [**List[EntityModel]**](EntityModel.md) |  | [optional] 
**addresses** | [**List[AddressModelWithEntity]**](AddressModelWithEntity.md) |  | [optional] 
**categories** | [**List[BasicModel]**](BasicModel.md) |  | [optional] 

## Example

```python
from moralis_evm.models.search_entities_response_collection_result import SearchEntitiesResponseCollectionResult

# TODO update the JSON string below
json = "{}"
# create an instance of SearchEntitiesResponseCollectionResult from a JSON string
search_entities_response_collection_result_instance = SearchEntitiesResponseCollectionResult.from_json(json)
# print the JSON string representation of the object
print(SearchEntitiesResponseCollectionResult.to_json())

# convert the object into a dict
search_entities_response_collection_result_dict = search_entities_response_collection_result_instance.to_dict()
# create an instance of SearchEntitiesResponseCollectionResult from a dict
search_entities_response_collection_result_from_dict = SearchEntitiesResponseCollectionResult.from_dict(search_entities_response_collection_result_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


