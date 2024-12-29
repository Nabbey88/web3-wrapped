# NormalizedMetadata


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** | The name or title of the NFT | [optional] 
**description** | **str** | A detailed description of the NFT | [optional] 
**image** | **str** | The URL of the NFT&#39;s image | [optional] 
**external_link** | **str** | A link to additional information | [optional] 
**animation_url** | **str** | An animated version of the NFT&#39;s image | [optional] 
**attributes** | [**List[NormalizedMetadataAttribute]**](NormalizedMetadataAttribute.md) |  | [optional] 

## Example

```python
from moralis_evm.models.normalized_metadata import NormalizedMetadata

# TODO update the JSON string below
json = "{}"
# create an instance of NormalizedMetadata from a JSON string
normalized_metadata_instance = NormalizedMetadata.from_json(json)
# print the JSON string representation of the object
print(NormalizedMetadata.to_json())

# convert the object into a dict
normalized_metadata_dict = normalized_metadata_instance.to_dict()
# create an instance of NormalizedMetadata from a dict
normalized_metadata_from_dict = NormalizedMetadata.from_dict(normalized_metadata_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


