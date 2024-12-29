# SoldPrice


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**last_sale** | [**SoldPriceLastSale**](SoldPriceLastSale.md) |  | 
**lowest_sale** | [**SoldPriceLowestSale**](SoldPriceLowestSale.md) |  | 
**highest_sale** | [**SoldPriceHighestSale**](SoldPriceHighestSale.md) |  | 
**average_sale** | [**SoldPriceAverageSale**](SoldPriceAverageSale.md) |  | 
**total_trades** | **float** | The total trades in the timeframe | [optional] 
**message** | **str** | The error message (if any) | [optional] 

## Example

```python
from moralis_evm.models.sold_price import SoldPrice

# TODO update the JSON string below
json = "{}"
# create an instance of SoldPrice from a JSON string
sold_price_instance = SoldPrice.from_json(json)
# print the JSON string representation of the object
print(SoldPrice.to_json())

# convert the object into a dict
sold_price_dict = sold_price_instance.to_dict()
# create an instance of SoldPrice from a dict
sold_price_from_dict = SoldPrice.from_dict(sold_price_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


