# GroupedTraitValuesInner

The trait values

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**trait_value** | **str** | The trait value | 
**count** | **float** | The total NFT in the collection with this trait | 
**percentage** | **float** | The rarity percentage of the trait | 
**rarity_label** | **str** | The rarity label of the trait | 

## Example

```python
from moralis_evm.models.grouped_trait_values_inner import GroupedTraitValuesInner

# TODO update the JSON string below
json = "{}"
# create an instance of GroupedTraitValuesInner from a JSON string
grouped_trait_values_inner_instance = GroupedTraitValuesInner.from_json(json)
# print the JSON string representation of the object
print(GroupedTraitValuesInner.to_json())

# convert the object into a dict
grouped_trait_values_inner_dict = grouped_trait_values_inner_instance.to_dict()
# create an instance of GroupedTraitValuesInner from a dict
grouped_trait_values_inner_from_dict = GroupedTraitValuesInner.from_dict(grouped_trait_values_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


