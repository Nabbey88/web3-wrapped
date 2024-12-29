# MetaplexNFT


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**metadata_uri** | **str** |  | 
**master_edition** | **bool** |  | 
**is_mutable** | **bool** |  | 
**primary_sale_happened** | **float** |  | 
**seller_fee_basis_points** | **float** |  | 
**update_authority** | **str** |  | 

## Example

```python
from moralis_solana.models.metaplex_nft import MetaplexNFT

# TODO update the JSON string below
json = "{}"
# create an instance of MetaplexNFT from a JSON string
metaplex_nft_instance = MetaplexNFT.from_json(json)
# print the JSON string representation of the object
print(MetaplexNFT.to_json())

# convert the object into a dict
metaplex_nft_dict = metaplex_nft_instance.to_dict()
# create an instance of MetaplexNFT from a dict
metaplex_nft_from_dict = MetaplexNFT.from_dict(metaplex_nft_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


