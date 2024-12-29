# TokenTimestamp


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**block_number** | **str** | The block number | 
**block_timestamp** | **str** | The block timestamp | 
**transaction_hash** | **str** | The hash of the transaction | 
**direction** | **str** |  | 

## Example

```python
from moralis_evm.models.token_timestamp import TokenTimestamp

# TODO update the JSON string below
json = "{}"
# create an instance of TokenTimestamp from a JSON string
token_timestamp_instance = TokenTimestamp.from_json(json)
# print the JSON string representation of the object
print(TokenTimestamp.to_json())

# convert the object into a dict
token_timestamp_dict = token_timestamp_instance.to_dict()
# create an instance of TokenTimestamp from a dict
token_timestamp_from_dict = TokenTimestamp.from_dict(token_timestamp_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


