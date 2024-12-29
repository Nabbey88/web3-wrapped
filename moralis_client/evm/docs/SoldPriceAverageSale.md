# SoldPriceAverageSale

The average sale of the NFT collection

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**price** | **str** | The price of the average sale | 
**price_formatted** | **str** | The formatted price of the average sale | 
**current_usd_value** | **str** | The USD price of the last sale at the current value | [optional] 

## Example

```python
from moralis_evm.models.sold_price_average_sale import SoldPriceAverageSale

# TODO update the JSON string below
json = "{}"
# create an instance of SoldPriceAverageSale from a JSON string
sold_price_average_sale_instance = SoldPriceAverageSale.from_json(json)
# print the JSON string representation of the object
print(SoldPriceAverageSale.to_json())

# convert the object into a dict
sold_price_average_sale_dict = sold_price_average_sale_instance.to_dict()
# create an instance of SoldPriceAverageSale from a dict
sold_price_average_sale_from_dict = SoldPriceAverageSale.from_dict(sold_price_average_sale_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


