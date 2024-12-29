# GetNFTBulkContractMetadataRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**addresses** | **List[str]** |  | 

## Example

```python
from moralis_evm.models.get_nft_bulk_contract_metadata_request import GetNFTBulkContractMetadataRequest

# TODO update the JSON string below
json = "{}"
# create an instance of GetNFTBulkContractMetadataRequest from a JSON string
get_nft_bulk_contract_metadata_request_instance = GetNFTBulkContractMetadataRequest.from_json(json)
# print the JSON string representation of the object
print(GetNFTBulkContractMetadataRequest.to_json())

# convert the object into a dict
get_nft_bulk_contract_metadata_request_dict = get_nft_bulk_contract_metadata_request_instance.to_dict()
# create an instance of GetNFTBulkContractMetadataRequest from a dict
get_nft_bulk_contract_metadata_request_from_dict = GetNFTBulkContractMetadataRequest.from_dict(get_nft_bulk_contract_metadata_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


