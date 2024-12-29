# NormalizedMetadataAttribute


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**trait_type** | **str** | The trait title or descriptor | [optional] 
**value** | **object** | The value of the attribute | [optional] 
**display_type** | **str** | The type the attribute value should be displayed as | [optional] 
**max_value** | **float** | For numeric values, the upper range | [optional] 
**trait_count** | **float** | The number of possible values for this trait | [optional] 
**order** | **float** | Order the trait should appear in the attribute list. | [optional] 

## Example

```python
from moralis_evm.models.normalized_metadata_attribute import NormalizedMetadataAttribute

# TODO update the JSON string below
json = "{}"
# create an instance of NormalizedMetadataAttribute from a JSON string
normalized_metadata_attribute_instance = NormalizedMetadataAttribute.from_json(json)
# print the JSON string representation of the object
print(NormalizedMetadataAttribute.to_json())

# convert the object into a dict
normalized_metadata_attribute_dict = normalized_metadata_attribute_instance.to_dict()
# create an instance of NormalizedMetadataAttribute from a dict
normalized_metadata_attribute_from_dict = NormalizedMetadataAttribute.from_dict(normalized_metadata_attribute_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


