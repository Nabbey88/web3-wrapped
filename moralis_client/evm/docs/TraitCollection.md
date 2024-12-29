# TraitCollection


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**page** | **int** | The current page of the result | [optional] 
**page_size** | **int** | The number of results per page | [optional] 
**cursor** | **str** | The cursor to get to the next page | [optional] 
**result** | [**List[Trait]**](Trait.md) |  | 

## Example

```python
from moralis_evm.models.trait_collection import TraitCollection

# TODO update the JSON string below
json = "{}"
# create an instance of TraitCollection from a JSON string
trait_collection_instance = TraitCollection.from_json(json)
# print the JSON string representation of the object
print(TraitCollection.to_json())

# convert the object into a dict
trait_collection_dict = trait_collection_instance.to_dict()
# create an instance of TraitCollection from a dict
trait_collection_from_dict = TraitCollection.from_dict(trait_collection_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


