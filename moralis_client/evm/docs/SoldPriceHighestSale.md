# SoldPriceHighestSale

The highest sale of the NFT collection

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**transaction_hash** | **str** | The transaction hash of the last sale | 
**block_timestamp** | **str** | The block timestamp of the last sale | 
**buyer_address** | **str** | The buyer address of the last sale | [optional] 
**seller_address** | **str** | The seller address of the last sale | [optional] 
**price** | **str** | The price of the last sale | 
**price_formatted** | **str** | The formatted price of the last sale | 
**usd_price_at_sale** | **str** | The USD price of the last sale at sale time | [optional] 
**current_usd_value** | **str** | The USD price of the last sale at the current value | [optional] 
**token_id** | **str** | The token ID that is sold | [optional] 
**payment_token** | [**SoldPriceLastSalePaymentToken**](SoldPriceLastSalePaymentToken.md) |  | 

## Example

```python
from moralis_evm.models.sold_price_highest_sale import SoldPriceHighestSale

# TODO update the JSON string below
json = "{}"
# create an instance of SoldPriceHighestSale from a JSON string
sold_price_highest_sale_instance = SoldPriceHighestSale.from_json(json)
# print the JSON string representation of the object
print(SoldPriceHighestSale.to_json())

# convert the object into a dict
sold_price_highest_sale_dict = sold_price_highest_sale_instance.to_dict()
# create an instance of SoldPriceHighestSale from a dict
sold_price_highest_sale_from_dict = SoldPriceHighestSale.from_dict(sold_price_highest_sale_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


