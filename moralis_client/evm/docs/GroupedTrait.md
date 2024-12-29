# GroupedTrait


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**trait_type** | **str** | The trait type | 
**values** | [**List[GroupedTraitValuesInner]**](GroupedTraitValuesInner.md) |  | 

## Example

```python
from moralis_evm.models.grouped_trait import GroupedTrait

# TODO update the JSON string below
json = "{}"
# create an instance of GroupedTrait from a JSON string
grouped_trait_instance = GroupedTrait.from_json(json)
# print the JSON string representation of the object
print(GroupedTrait.to_json())

# convert the object into a dict
grouped_trait_dict = grouped_trait_instance.to_dict()
# create an instance of GroupedTrait from a dict
grouped_trait_from_dict = GroupedTrait.from_dict(grouped_trait_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


