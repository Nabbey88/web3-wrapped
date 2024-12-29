# GroupedTraitCollection


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**traits** | [**List[GroupedTrait]**](GroupedTrait.md) |  | [optional] 

## Example

```python
from moralis_evm.models.grouped_trait_collection import GroupedTraitCollection

# TODO update the JSON string below
json = "{}"
# create an instance of GroupedTraitCollection from a JSON string
grouped_trait_collection_instance = GroupedTraitCollection.from_json(json)
# print the JSON string representation of the object
print(GroupedTraitCollection.to_json())

# convert the object into a dict
grouped_trait_collection_dict = grouped_trait_collection_instance.to_dict()
# create an instance of GroupedTraitCollection from a dict
grouped_trait_collection_from_dict = GroupedTraitCollection.from_dict(grouped_trait_collection_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


