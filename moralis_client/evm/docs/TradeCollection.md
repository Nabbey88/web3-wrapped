# TradeCollection


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**page** | **int** | The current page of the result | [optional] 
**page_size** | **int** | The number of results per page | [optional] 
**cursor** | **str** | The cursor to get to the next page | [optional] 
**result** | [**List[Trade]**](Trade.md) |  | 

## Example

```python
from moralis_evm.models.trade_collection import TradeCollection

# TODO update the JSON string below
json = "{}"
# create an instance of TradeCollection from a JSON string
trade_collection_instance = TradeCollection.from_json(json)
# print the JSON string representation of the object
print(TradeCollection.to_json())

# convert the object into a dict
trade_collection_dict = trade_collection_instance.to_dict()
# create an instance of TradeCollection from a dict
trade_collection_from_dict = TradeCollection.from_dict(trade_collection_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


