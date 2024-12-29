# SoldPriceLastSalePaymentToken

The ERC20 token that is being traded with

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token_name** | **str** | The token name | 
**token_symbol** | **str** | The token symbol | 
**token_logo** | **str** | The token logo | 
**token_decimals** | **str** | The token decimals | 
**token_address** | **str** | The token address | 

## Example

```python
from moralis_evm.models.sold_price_last_sale_payment_token import SoldPriceLastSalePaymentToken

# TODO update the JSON string below
json = "{}"
# create an instance of SoldPriceLastSalePaymentToken from a JSON string
sold_price_last_sale_payment_token_instance = SoldPriceLastSalePaymentToken.from_json(json)
# print the JSON string representation of the object
print(SoldPriceLastSalePaymentToken.to_json())

# convert the object into a dict
sold_price_last_sale_payment_token_dict = sold_price_last_sale_payment_token_instance.to_dict()
# create an instance of SoldPriceLastSalePaymentToken from a dict
sold_price_last_sale_payment_token_from_dict = SoldPriceLastSalePaymentToken.from_dict(sold_price_last_sale_payment_token_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


