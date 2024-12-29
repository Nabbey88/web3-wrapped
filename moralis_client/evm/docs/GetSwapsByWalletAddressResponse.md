# GetSwapsByWalletAddressResponse


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**page** | **int** | The current page of the result | [optional] 
**page_size** | **int** | The number of results per page | [optional] 
**cursor** | **str** | The cursor to get to the next page | [optional] 
**result** | [**List[SwapsByWalletAddressResult]**](SwapsByWalletAddressResult.md) |  | 

## Example

```python
from moralis_evm.models.get_swaps_by_wallet_address_response import GetSwapsByWalletAddressResponse

# TODO update the JSON string below
json = "{}"
# create an instance of GetSwapsByWalletAddressResponse from a JSON string
get_swaps_by_wallet_address_response_instance = GetSwapsByWalletAddressResponse.from_json(json)
# print the JSON string representation of the object
print(GetSwapsByWalletAddressResponse.to_json())

# convert the object into a dict
get_swaps_by_wallet_address_response_dict = get_swaps_by_wallet_address_response_instance.to_dict()
# create an instance of GetSwapsByWalletAddressResponse from a dict
get_swaps_by_wallet_address_response_from_dict = GetSwapsByWalletAddressResponse.from_dict(get_swaps_by_wallet_address_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


