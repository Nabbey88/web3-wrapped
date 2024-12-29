# BlockDate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**var_date** | **str** | The date of the block | 
**block** | **float** | The block number | 
**timestamp** | **float** | The timestamp of the block | 
**block_timestamp** | **str** | The timestamp of the block | [optional] 
**hash** | **str** | The block hash | [optional] 
**parent_hash** | **str** | The block hash of the parent block | [optional] 

## Example

```python
from moralis_evm.models.block_date import BlockDate

# TODO update the JSON string below
json = "{}"
# create an instance of BlockDate from a JSON string
block_date_instance = BlockDate.from_json(json)
# print the JSON string representation of the object
print(BlockDate.to_json())

# convert the object into a dict
block_date_dict = block_date_instance.to_dict()
# create an instance of BlockDate from a dict
block_date_from_dict = BlockDate.from_dict(block_date_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


