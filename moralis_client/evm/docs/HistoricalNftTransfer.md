# HistoricalNftTransfer


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**transaction_hash** | **str** | The transaction hash | 
**address** | **str** | The address of the token | 
**block_timestamp** | **str** | The block timestamp | 
**block_number** | **str** | The block number | 
**block_hash** | **str** | The block hash | 
**to_address** | **str** | The recipient | [optional] 
**from_address** | **str** | The sender | 
**token_ids** | **List[str]** | The token ids of the tokens that were transferred | 
**amounts** | **List[str]** | The amounts that were transferred | 
**contract_type** | **str** | They contract type of the transfer | 

## Example

```python
from moralis_evm.models.historical_nft_transfer import HistoricalNftTransfer

# TODO update the JSON string below
json = "{}"
# create an instance of HistoricalNftTransfer from a JSON string
historical_nft_transfer_instance = HistoricalNftTransfer.from_json(json)
# print the JSON string representation of the object
print(HistoricalNftTransfer.to_json())

# convert the object into a dict
historical_nft_transfer_dict = historical_nft_transfer_instance.to_dict()
# create an instance of HistoricalNftTransfer from a dict
historical_nft_transfer_from_dict = HistoricalNftTransfer.from_dict(historical_nft_transfer_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


