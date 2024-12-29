# IpfsFile


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**path** | **str** | Path to the file | 

## Example

```python
from moralis_evm.models.ipfs_file import IpfsFile

# TODO update the JSON string below
json = "{}"
# create an instance of IpfsFile from a JSON string
ipfs_file_instance = IpfsFile.from_json(json)
# print the JSON string representation of the object
print(IpfsFile.to_json())

# convert the object into a dict
ipfs_file_dict = ipfs_file_instance.to_dict()
# create an instance of IpfsFile from a dict
ipfs_file_from_dict = IpfsFile.from_dict(ipfs_file_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


