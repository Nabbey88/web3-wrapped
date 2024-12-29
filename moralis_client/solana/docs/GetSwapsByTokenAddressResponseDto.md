# GetSwapsByTokenAddressResponseDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**page** | **float** |  | 
**page_size** | **float** |  | 
**cursor** | **str** |  | 
**result** | [**List[SwapTransactionForWalletAndTokenDto]**](SwapTransactionForWalletAndTokenDto.md) |  | 

## Example

```python
from moralis_solana.models.get_swaps_by_token_address_response_dto import GetSwapsByTokenAddressResponseDto

# TODO update the JSON string below
json = "{}"
# create an instance of GetSwapsByTokenAddressResponseDto from a JSON string
get_swaps_by_token_address_response_dto_instance = GetSwapsByTokenAddressResponseDto.from_json(json)
# print the JSON string representation of the object
print(GetSwapsByTokenAddressResponseDto.to_json())

# convert the object into a dict
get_swaps_by_token_address_response_dto_dict = get_swaps_by_token_address_response_dto_instance.to_dict()
# create an instance of GetSwapsByTokenAddressResponseDto from a dict
get_swaps_by_token_address_response_dto_from_dict = GetSwapsByTokenAddressResponseDto.from_dict(get_swaps_by_token_address_response_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


