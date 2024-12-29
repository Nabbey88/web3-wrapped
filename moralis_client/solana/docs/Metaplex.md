# Metaplex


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
from moralis_solana.models.metaplex import Metaplex

# TODO update the JSON string below
json = "{}"
# create an instance of Metaplex from a JSON string
metaplex_instance = Metaplex.from_json(json)
# print the JSON string representation of the object
print(Metaplex.to_json())

# convert the object into a dict
metaplex_dict = metaplex_instance.to_dict()
# create an instance of Metaplex from a dict
metaplex_from_dict = Metaplex.from_dict(metaplex_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


