# GetSwapsByPairAddressResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**page** | **float** |  | 
**page_size** | **float** |  | 
**cursor** | **str** |  | 
**exchange_name** | **str** |  | 
**exchange_logo** | **str** |  | 
**exchange_address** | **str** |  | 
**pair_label** | **str** |  | 
**pair_address** | **str** |  | 
**base_token** | [**SwapsByPairAddressTokenMetadata**](SwapsByPairAddressTokenMetadata.md) |  | 
**quote_token** | [**SwapsByPairAddressTokenMetadata**](SwapsByPairAddressTokenMetadata.md) |  | 
**result** | [**List[SwapTransaction]**](SwapTransaction.md) |  | 

## Example

```python
from moralis_solana.models.get_swaps_by_pair_address_response import GetSwapsByPairAddressResponse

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


