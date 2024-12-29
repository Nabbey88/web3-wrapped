# Media


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**mimetype** | **str** | The mimetype of the media file [see https://developer.mozilla.org/en-US/docs/Web/HTTP/Basics_of_HTTP/MIME_types/Common_types] | [optional] 
**category** | **str** |  | [optional] 
**status** | **str** | &lt;table&gt;&lt;tr&gt;&lt;td&gt;success&lt;/td&gt;&lt;td&gt;The NFT Preview was created / retrieved successfully&lt;/td&gt;&lt;/tr&gt;&lt;tr&gt;&lt;td&gt;processing&lt;/td&gt;&lt;td&gt;The NFT Preview was not found and has been submitted for generation.&lt;/td&gt;&lt;/tr&gt;&lt;tr&gt;&lt;td&gt;unsupported_media&lt;/td&gt;&lt;td&gt;The mime-type of the NFT&#39;s media file indicates a type not currently supported.&lt;/td&gt;&lt;/tr&gt;&lt;tr&gt;&lt;td&gt;invalid_url&lt;/td&gt;&lt;td&gt;The &#39;image&#39; URL from the NFT&#39;s metadata is not a valid URL and cannot be processed.&lt;/td&gt;&lt;/tr&gt;&lt;tr&gt;&lt;td&gt;host_unavailable&lt;/td&gt;&lt;td&gt;The &#39;image&#39; URL from the NFT&#39;s metadata returned an HttpCode indicating the host / file is not available.&lt;/td&gt;&lt;/tr&gt;&lt;tr&gt;&lt;td&gt;temporarily_unavailable&lt;/td&gt;&lt;td&gt;The attempt to load / parse the NFT media file failed (usually due to rate limiting) and will be tried again at next request.&lt;/td&gt;&lt;/tr&gt;&lt;/table&gt; | [optional] 
**original_media_url** | **str** | The url of the original media file. | [optional] 
**updated_at** | **str** | The timestamp of the last update to this NFT media record. | [optional] 
**parent_hash** | **str** | Hash value of the original media file. | [optional] 
**media_collection** | [**MediaCollection**](MediaCollection.md) |  | [optional] 

## Example

```python
from moralis_evm.models.media import Media

# TODO update the JSON string below
json = "{}"
# create an instance of Media from a JSON string
media_instance = Media.from_json(json)
# print the JSON string representation of the object
print(Media.to_json())

# convert the object into a dict
media_dict = media_instance.to_dict()
# create an instance of Media from a dict
media_from_dict = Media.from_dict(media_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


