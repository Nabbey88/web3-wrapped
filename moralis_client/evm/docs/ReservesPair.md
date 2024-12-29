# ReservesPair


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**reserve0** | **str** |  | [optional] 
**reserve1** | **str** |  | [optional] 

## Example

```python
from moralis_evm.models.reserves_pair import ReservesPair

# TODO update the JSON string below
json = "{}"
# create an instance of ReservesPair from a JSON string
reserves_pair_instance = ReservesPair.from_json(json)
# print the JSON string representation of the object
print(ReservesPair.to_json())

# convert the object into a dict
reserves_pair_dict = reserves_pair_instance.to_dict()
# create an instance of ReservesPair from a dict
reserves_pair_from_dict = ReservesPair.from_dict(reserves_pair_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


