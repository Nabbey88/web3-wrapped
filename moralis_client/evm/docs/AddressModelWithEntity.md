# AddressModelWithEntity


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**entity** | [**BasicModel**](.md) |  | [optional] 
**address** | **str** | The address | [optional] 
**chain** | **str** | The chain | [optional] 
**is_multi_chain** | **bool** | Indicates if the address is multi chain | [optional] 
**primary_label** | **str** | The primary label | [optional] 

## Example

```python
from moralis_evm.models.address_model_with_entity import AddressModelWithEntity

# TODO update the JSON string below
json = "{}"
# create an instance of AddressModelWithEntity from a JSON string
address_model_with_entity_instance = AddressModelWithEntity.from_json(json)
# print the JSON string representation of the object
print(AddressModelWithEntity.to_json())

# convert the object into a dict
address_model_with_entity_dict = address_model_with_entity_instance.to_dict()
# create an instance of AddressModelWithEntity from a dict
address_model_with_entity_from_dict = AddressModelWithEntity.from_dict(address_model_with_entity_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


