# SearchEntitiesResponseCollection


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**page** | **int** | The current page of the result | [optional] 
**page_size** | **int** | The number of results per page | [optional] 
**result** | [**SearchEntitiesResponseCollectionResult**](SearchEntitiesResponseCollectionResult.md) |  | 

## Example

```python
from moralis_evm.models.search_entities_response_collection import SearchEntitiesResponseCollection

# TODO update the JSON string below
json = "{}"
# create an instance of SearchEntitiesResponseCollection from a JSON string
search_entities_response_collection_instance = SearchEntitiesResponseCollection.from_json(json)
# print the JSON string representation of the object
print(SearchEntitiesResponseCollection.to_json())

# convert the object into a dict
search_entities_response_collection_dict = search_entities_response_collection_instance.to_dict()
# create an instance of SearchEntitiesResponseCollection from a dict
search_entities_response_collection_from_dict = SearchEntitiesResponseCollection.from_dict(search_entities_response_collection_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


