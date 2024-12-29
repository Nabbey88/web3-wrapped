# TokenPriceItem


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token_address** | **str** | The contract address | 
**exchange** | **str** | The exchange | [optional] 
**to_block** | **str** | The block number | [optional] 

## Example

```python
from moralis_evm.models.token_price_item import TokenPriceItem

# TODO update the JSON string below
json = "{}"
# create an instance of TokenPriceItem from a JSON string
token_price_item_instance = TokenPriceItem.from_json(json)
# print the JSON string representation of the object
print(TokenPriceItem.to_json())

# convert the object into a dict
token_price_item_dict = token_price_item_instance.to_dict()
# create an instance of TokenPriceItem from a dict
token_price_item_from_dict = TokenPriceItem.from_dict(token_price_item_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


