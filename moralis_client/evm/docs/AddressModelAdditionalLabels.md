# AddressModelAdditionalLabels


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**additional_labels** | **List[str]** |  | [optional] 
**address** | **str** | The address | [optional] 
**chain** | **str** | The chain | [optional] 
**is_multi_chain** | **bool** | Indicates if the address is multi chain | [optional] 
**primary_label** | **str** | The primary label | [optional] 

## Example

```python
from moralis_evm.models.address_model_additional_labels import AddressModelAdditionalLabels

# TODO update the JSON string below
json = "{}"
# create an instance of AddressModelAdditionalLabels from a JSON string
address_model_additional_labels_instance = AddressModelAdditionalLabels.from_json(json)
# print the JSON string representation of the object
print(AddressModelAdditionalLabels.to_json())

# convert the object into a dict
address_model_additional_labels_dict = address_model_additional_labels_instance.to_dict()
# create an instance of AddressModelAdditionalLabels from a dict
address_model_additional_labels_from_dict = AddressModelAdditionalLabels.from_dict(address_model_additional_labels_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


