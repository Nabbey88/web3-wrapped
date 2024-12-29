# Erc20Metadata


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**address** | **str** | The address of the token contract | 
**address_label** | **str** | The label of the address | [optional] 
**name** | **str** | The name of the token contract | 
**symbol** | **str** | The symbol of the NFT contract | 
**decimals** | **str** | The number of decimals on the token | 
**logo** | **str** | The logo of the token | [optional] 
**logo_hash** | **str** | The logo hash | [optional] 
**thumbnail** | **str** | The thumbnail of the logo | [optional] 
**total_supply** | **str** | Total tokens created minus any that have been burned | [optional] 
**total_supply_formatted** | **str** | Total tokens created minus any that have been burned (decimal formatted) | [optional] 
**fully_diluted_valuation** | **str** | Fully Diluted Valuation (FDV), this represents the token&#39;s Current Price x Total Supply | [optional] 
**block_number** | **str** |  | [optional] 
**validated** | **float** |  | [optional] 
**created_at** | **str** | The timestamp of when the erc20 token was created | 
**possible_spam** | **bool** | Indicates if a contract is possibly a spam contract | 
**verified_contract** | **bool** | Indicates if a contract is verified | [optional] 
**categories** | **List[str]** | Categories of the token | [optional] 
**links** | **Dict[str, str]** | Social links of the token | [optional] 

## Example

```python
from moralis_evm.models.erc20_metadata import Erc20Metadata

# TODO update the JSON string below
json = "{}"
# create an instance of Erc20Metadata from a JSON string
erc20_metadata_instance = Erc20Metadata.from_json(json)
# print the JSON string representation of the object
print(Erc20Metadata.to_json())

# convert the object into a dict
erc20_metadata_dict = erc20_metadata_instance.to_dict()
# create an instance of Erc20Metadata from a dict
erc20_metadata_from_dict = Erc20Metadata.from_dict(erc20_metadata_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


