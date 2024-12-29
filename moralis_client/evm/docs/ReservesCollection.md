# ReservesCollection


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token0** | [**ReservesCollectionToken0**](ReservesCollectionToken0.md) |  | [optional] 
**token1** | [**ReservesCollectionToken1**](ReservesCollectionToken1.md) |  | [optional] 
**pair_address** | **str** |  | [optional] 

## Example

```python
from moralis_evm.models.reserves_collection import ReservesCollection

# TODO update the JSON string below
json = "{}"
# create an instance of ReservesCollection from a JSON string
reserves_collection_instance = ReservesCollection.from_json(json)
# print the JSON string representation of the object
print(ReservesCollection.to_json())

# convert the object into a dict
reserves_collection_dict = reserves_collection_instance.to_dict()
# create an instance of ReservesCollection from a dict
reserves_collection_from_dict = ReservesCollection.from_dict(reserves_collection_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


