# MediaCollection


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**low** | [**MediaItem**](MediaItem.md) |  | 
**medium** | [**MediaItem**](MediaItem.md) |  | 
**high** | [**MediaItem**](MediaItem.md) |  | 

## Example

```python
from moralis_evm.models.media_collection import MediaCollection

# TODO update the JSON string below
json = "{}"
# create an instance of MediaCollection from a JSON string
media_collection_instance = MediaCollection.from_json(json)
# print the JSON string representation of the object
print(MediaCollection.to_json())

# convert the object into a dict
media_collection_dict = media_collection_instance.to_dict()
# create an instance of MediaCollection from a dict
media_collection_from_dict = MediaCollection.from_dict(media_collection_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


