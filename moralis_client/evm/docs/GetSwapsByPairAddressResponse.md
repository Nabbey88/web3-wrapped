# GetSwapsByPairAddressResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**page** | **int** | The current page of the result | [optional] 
**page_size** | **int** | The number of results per page | [optional] 
**cursor** | **str** | The cursor to get to the next page | [optional] 
**exchange_address** | **str** |  | [optional] 
**exchange_name** | **str** |  | [optional] 
**exchange_logo** | **str** |  | [optional] 
**pair_label** | **str** |  | [optional] 
**pair_address** | **str** |  | [optional] 
**base_token** | [**TokenTransactionTokenMetadata**](TokenTransactionTokenMetadata.md) |  | [optional] 
**quote_token** | [**TokenTransactionTokenMetadata**](TokenTransactionTokenMetadata.md) |  | [optional] 
**result** | [**List[SwapsByPairAddressResult]**](SwapsByPairAddressResult.md) |  | 

## Example

```python
from moralis_evm.models.get_swaps_by_pair_address_response import GetSwapsByPairAddressResponse

# TODO update the JSON string below
json = "{}"
# create an instance of GetSwapsByPairAddressResponse from a JSON string
get_swaps_by_pair_address_response_instance = GetSwapsByPairAddressResponse.from_json(json)
# print the JSON string representation of the object
print(GetSwapsByPairAddressResponse.to_json())

# convert the object into a dict
get_swaps_by_pair_address_response_dict = get_swaps_by_pair_address_response_instance.to_dict()
# create an instance of GetSwapsByPairAddressResponse from a dict
get_swaps_by_pair_address_response_from_dict = GetSwapsByPairAddressResponse.from_dict(get_swaps_by_pair_address_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


