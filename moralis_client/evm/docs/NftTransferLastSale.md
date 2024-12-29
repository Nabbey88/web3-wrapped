# NftTransferLastSale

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
**payment_token** | [**SoldPriceLastSalePaymentToken**](SoldPriceLastSalePaymentToken.md) |  | 

## Example

```python
from moralis_evm.models.nft_transfer_last_sale import NftTransferLastSale

# TODO update the JSON string below
json = "{}"
# create an instance of NftTransferLastSale from a JSON string
nft_transfer_last_sale_instance = NftTransferLastSale.from_json(json)
# print the JSON string representation of the object
print(NftTransferLastSale.to_json())

# convert the object into a dict
nft_transfer_last_sale_dict = nft_transfer_last_sale_instance.to_dict()
# create an instance of NftTransferLastSale from a dict
nft_transfer_last_sale_from_dict = NftTransferLastSale.from_dict(nft_transfer_last_sale_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


