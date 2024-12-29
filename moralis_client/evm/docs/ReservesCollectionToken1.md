# ReservesCollectionToken1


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
from moralis_evm.models.reserves_collection_token1 import ReservesCollectionToken1

# TODO update the JSON string below
json = "{}"
# create an instance of ReservesCollectionToken1 from a JSON string
reserves_collection_token1_instance = ReservesCollectionToken1.from_json(json)
# print the JSON string representation of the object
print(ReservesCollectionToken1.to_json())

# convert the object into a dict
reserves_collection_token1_dict = reserves_collection_token1_instance.to_dict()
# create an instance of ReservesCollectionToken1 from a dict
reserves_collection_token1_from_dict = ReservesCollectionToken1.from_dict(reserves_collection_token1_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


