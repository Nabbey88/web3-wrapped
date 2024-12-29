# EntityModelWithAddress


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**addresses** | [**List[AddressModelAdditionalLabels]**](AddressModelAdditionalLabels.md) |  | [optional] 
**name** | **str** | The name of the entity | [optional] 
**id** | **str** | The id of the entity | [optional] 
**logo** | **str** | The logo of the entity | [optional] 
**bio** | **str** | The bio of the entity | [optional] 
**description** | **str** | The description of the entity | [optional] 
**website** | **str** | The website of the entity | [optional] 
**twitter** | **str** | The twitter of the entity | [optional] 
**type** | **str** | The type of the entity | [optional] 

## Example

```python
from moralis_evm.models.entity_model_with_address import EntityModelWithAddress

# TODO update the JSON string below
json = "{}"
# create an instance of EntityModelWithAddress from a JSON string
entity_model_with_address_instance = EntityModelWithAddress.from_json(json)
# print the JSON string representation of the object
print(EntityModelWithAddress.to_json())

# convert the object into a dict
entity_model_with_address_dict = entity_model_with_address_instance.to_dict()
# create an instance of EntityModelWithAddress from a dict
entity_model_with_address_from_dict = EntityModelWithAddress.from_dict(entity_model_with_address_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


