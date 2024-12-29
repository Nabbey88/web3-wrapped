# NftLastSale

The last sale of the NFT collection

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**transaction_hash** | **str** | The transaction hash of the last sale | 
**block_timestamp** | **str** | The block timestamp of the last sale | 
**price** | **str** | The price of the last sale | 
**price_formatted** | **str** | The formatted price of the last sale | 
**usd_price** | **str** | The USD price of the last sale | [optional] 
**buyer_address** | **str** | The buyer address of the last sale | 
**seller_address** | **str** | The seller address of the last sale | 
**token_name** | **str** | The token name | 
**token_symbol** | **str** | The token symbol | 
**token_logo** | **str** | The token logo | 
**token_decimals** | **str** | The token decimals | 
**token_address** | **str** | The token address | 

## Example

```python
from moralis_evm.models.nft_last_sale import NftLastSale

# TODO update the JSON string below
json = "{}"
# create an instance of NftLastSale from a JSON string
nft_last_sale_instance = NftLastSale.from_json(json)
# print the JSON string representation of the object
print(NftLastSale.to_json())

# convert the object into a dict
nft_last_sale_dict = nft_last_sale_instance.to_dict()
# create an instance of NftLastSale from a dict
nft_last_sale_from_dict = NftLastSale.from_dict(nft_last_sale_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


