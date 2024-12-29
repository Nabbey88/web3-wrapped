# Ens


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | Resolved ENS address | 

## Example

```python
from moralis_evm.models.ens import Ens

# TODO update the JSON string below
json = "{}"
# create an instance of Ens from a JSON string
ens_instance = Ens.from_json(json)
# print the JSON string representation of the object
print(Ens.to_json())

# convert the object into a dict
ens_dict = ens_instance.to_dict()
# create an instance of Ens from a dict
ens_from_dict = Ens.from_dict(ens_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


