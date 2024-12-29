# IpfsFileRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**path** | **str** | Path to the file | 
**content** | **str** | Base64 or JSON | 

## Example

```python
from moralis_evm.models.ipfs_file_request import IpfsFileRequest

# TODO update the JSON string below
json = "{}"
# create an instance of IpfsFileRequest from a JSON string
ipfs_file_request_instance = IpfsFileRequest.from_json(json)
# print the JSON string representation of the object
print(IpfsFileRequest.to_json())

# convert the object into a dict
ipfs_file_request_dict = ipfs_file_request_instance.to_dict()
# create an instance of IpfsFileRequest from a dict
ipfs_file_request_from_dict = IpfsFileRequest.from_dict(ipfs_file_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


