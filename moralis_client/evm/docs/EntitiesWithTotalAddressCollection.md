# EntitiesWithTotalAddressCollection


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**page** | **int** | The current page of the result | [optional] 
**page_size** | **int** | The number of results per page | [optional] 
**result** | [**List[EntityModelWithTotalAddress]**](EntityModelWithTotalAddress.md) |  | 

## Example

```python
from moralis_evm.models.entities_with_total_address_collection import EntitiesWithTotalAddressCollection

# TODO update the JSON string below
json = "{}"
# create an instance of EntitiesWithTotalAddressCollection from a JSON string
entities_with_total_address_collection_instance = EntitiesWithTotalAddressCollection.from_json(json)
# print the JSON string representation of the object
print(EntitiesWithTotalAddressCollection.to_json())

# convert the object into a dict
entities_with_total_address_collection_dict = entities_with_total_address_collection_instance.to_dict()
# create an instance of EntitiesWithTotalAddressCollection from a dict
entities_with_total_address_collection_from_dict = EntitiesWithTotalAddressCollection.from_dict(entities_with_total_address_collection_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


