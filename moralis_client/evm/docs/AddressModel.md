# AddressModel


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**address** | **str** | The address | [optional] 
**chain** | **str** | The chain | [optional] 
**is_multi_chain** | **bool** | Indicates if the address is multi chain | [optional] 
**primary_label** | **str** | The primary label | [optional] 

## Example

```python
from moralis_evm.models.address_model import AddressModel

# TODO update the JSON string below
json = "{}"
# create an instance of AddressModel from a JSON string
address_model_instance = AddressModel.from_json(json)
# print the JSON string representation of the object
print(AddressModel.to_json())

# convert the object into a dict
address_model_dict = address_model_instance.to_dict()
# create an instance of AddressModel from a dict
address_model_from_dict = AddressModel.from_dict(address_model_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


