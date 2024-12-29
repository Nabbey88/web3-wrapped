# LogVerbose


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**log_index** | **str** |  | 
**transaction_hash** | **str** | The hash of the transaction | 
**transaction_index** | **str** |  | 
**address** | **str** | The address of the contract | 
**data** | **str** | The data of the log | 
**topic0** | **str** |  | 
**topic1** | **str** |  | [optional] 
**topic2** | **str** |  | [optional] 
**topic3** | **str** |  | [optional] 
**block_timestamp** | **str** | The timestamp of the block | 
**block_number** | **str** | The block number | 
**block_hash** | **str** | The hash of the block | 
**decoded_event** | [**DecodedEvent**](.md) |  | 

## Example

```python
from moralis_evm.models.log_verbose import LogVerbose

# TODO update the JSON string below
json = "{}"
# create an instance of LogVerbose from a JSON string
log_verbose_instance = LogVerbose.from_json(json)
# print the JSON string representation of the object
print(LogVerbose.to_json())

# convert the object into a dict
log_verbose_dict = log_verbose_instance.to_dict()
# create an instance of LogVerbose from a dict
log_verbose_from_dict = LogVerbose.from_dict(log_verbose_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


