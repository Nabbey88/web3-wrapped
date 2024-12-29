# Trait


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**trait_type** | **str** | The trait type | 
**trait_value** | **str** | The trait value | 
**count** | **float** | The total NFT in the collection with this trait | 
**percentage** | **float** | The rarity percentage of the trait | 
**rarity_label** | **str** | The rarity label of the trait | 

## Example

```python
from moralis_evm.models.trait import Trait

# TODO update the JSON string below
json = "{}"
# create an instance of Trait from a JSON string
trait_instance = Trait.from_json(json)
# print the JSON string representation of the object
print(Trait.to_json())

# convert the object into a dict
trait_dict = trait_instance.to_dict()
# create an instance of Trait from a dict
trait_from_dict = Trait.from_dict(trait_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


