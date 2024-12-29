# SwapsByPairAddressTokenMetadata


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**address** | **str** |  | 
**name** | **str** |  | 
**symbol** | **str** |  | 
**logo** | **str** |  | 
**decimals** | **str** |  | 

## Example

```python
from moralis_solana.models.swaps_by_pair_address_token_metadata import SwapsByPairAddressTokenMetadata

# TODO update the JSON string below
json = "{}"
# create an instance of SwapsByPairAddressTokenMetadata from a JSON string
swaps_by_pair_address_token_metadata_instance = SwapsByPairAddressTokenMetadata.from_json(json)
# print the JSON string representation of the object
print(SwapsByPairAddressTokenMetadata.to_json())

# convert the object into a dict
swaps_by_pair_address_token_metadata_dict = swaps_by_pair_address_token_metadata_instance.to_dict()
# create an instance of SwapsByPairAddressTokenMetadata from a dict
swaps_by_pair_address_token_metadata_from_dict = SwapsByPairAddressTokenMetadata.from_dict(swaps_by_pair_address_token_metadata_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


