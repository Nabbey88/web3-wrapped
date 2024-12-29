# MetadataResync


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** | The status of the resync request | 

## Example

```python
from moralis_evm.models.metadata_resync import MetadataResync

# TODO update the JSON string below
json = "{}"
# create an instance of MetadataResync from a JSON string
metadata_resync_instance = MetadataResync.from_json(json)
# print the JSON string representation of the object
print(MetadataResync.to_json())

# convert the object into a dict
metadata_resync_dict = metadata_resync_instance.to_dict()
# create an instance of MetadataResync from a dict
metadata_resync_from_dict = MetadataResync.from_dict(metadata_resync_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


