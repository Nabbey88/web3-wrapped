# HistoricalContractFloorResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**page** | **int** | The current page of the result | [optional] 
**page_size** | **int** | The number of results per page | [optional] 
**cursor** | **str** | The cursor to get to the next page | [optional] 
**result** | [**List[HistoricalContractFloorPrice]**](HistoricalContractFloorPrice.md) | List of historical contract floor prices at various intervals. | 

## Example

```python
from moralis_evm.models.historical_contract_floor_response import HistoricalContractFloorResponse

# TODO update the JSON string below
json = "{}"
# create an instance of HistoricalContractFloorResponse from a JSON string
historical_contract_floor_response_instance = HistoricalContractFloorResponse.from_json(json)
# print the JSON string representation of the object
print(HistoricalContractFloorResponse.to_json())

# convert the object into a dict
historical_contract_floor_response_dict = historical_contract_floor_response_instance.to_dict()
# create an instance of HistoricalContractFloorResponse from a dict
historical_contract_floor_response_from_dict = HistoricalContractFloorResponse.from_dict(historical_contract_floor_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


