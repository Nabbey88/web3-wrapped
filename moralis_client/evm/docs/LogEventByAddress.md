# LogEventByAddress


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**transaction_hash** | **str** | The transaction hash | 
**address** | **str** | The address of the contract | 
**block_timestamp** | **str** | The block timestamp | 
**block_number** | **str** | The block number | 
**block_hash** | **str** | The block hash | 
**data** | **str** | The data of the log | 
**topic0** | **str** |  | 
**topic1** | **str** |  | 
**topic2** | **str** |  | 
**topic3** | **str** |  | 
**transaction_index** | **int** | The Transaction index of the log within the block | 
**log_index** | **int** | The log index of the log within the block | 

## Example

```python
from moralis_evm.models.log_event_by_address import LogEventByAddress

# TODO update the JSON string below
json = "{}"
# create an instance of LogEventByAddress from a JSON string
log_event_by_address_instance = LogEventByAddress.from_json(json)
# print the JSON string representation of the object
print(LogEventByAddress.to_json())

# convert the object into a dict
log_event_by_address_dict = log_event_by_address_instance.to_dict()
# create an instance of LogEventByAddress from a dict
log_event_by_address_from_dict = LogEventByAddress.from_dict(log_event_by_address_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


