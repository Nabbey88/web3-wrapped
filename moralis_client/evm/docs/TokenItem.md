# TokenItem


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token_address** | **str** | The contract address | [optional] 
**token_id** | **str** | The id of the token | [optional] 

## Example

```python
from moralis_evm.models.token_item import TokenItem

# TODO update the JSON string below
json = "{}"
# create an instance of TokenItem from a JSON string
token_item_instance = TokenItem.from_json(json)
# print the JSON string representation of the object
print(TokenItem.to_json())

# convert the object into a dict
token_item_dict = token_item_instance.to_dict()
# create an instance of TokenItem from a dict
token_item_from_dict = TokenItem.from_dict(token_item_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


