# Log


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

## Example

```python
from moralis_evm.models.log import Log

# TODO update the JSON string below
json = "{}"
# create an instance of Log from a JSON string
log_instance = Log.from_json(json)
# print the JSON string representation of the object
print(Log.to_json())

# convert the object into a dict
log_dict = log_instance.to_dict()
# create an instance of Log from a dict
log_from_dict = Log.from_dict(log_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


