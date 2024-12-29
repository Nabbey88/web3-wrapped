# ReservesCollectionToken0


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**address** | **str** |  | [optional] 
**name** | **str** |  | [optional] 
**symbol** | **str** |  | [optional] 
**decimals** | **str** |  | [optional] 
**logo** | **str** |  | [optional] 
**logo_hash** | **str** |  | [optional] 
**thumbnail** | **str** |  | [optional] 
**block_number** | **str** |  | [optional] 
**validated** | **float** |  | [optional] 
**created_at** | **str** |  | [optional] 

## Example

```python
from moralis_evm.models.reserves_collection_token0 import ReservesCollectionToken0

# TODO update the JSON string below
json = "{}"
# create an instance of ReservesCollectionToken0 from a JSON string
reserves_collection_token0_instance = ReservesCollectionToken0.from_json(json)
# print the JSON string representation of the object
print(ReservesCollectionToken0.to_json())

# convert the object into a dict
reserves_collection_token0_dict = reserves_collection_token0_instance.to_dict()
# create an instance of ReservesCollectionToken0 from a dict
reserves_collection_token0_from_dict = ReservesCollectionToken0.from_dict(reserves_collection_token0_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


