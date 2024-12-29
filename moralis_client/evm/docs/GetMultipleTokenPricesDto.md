# GetMultipleTokenPricesDto


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tokens** | [**List[TokenPriceItem]**](TokenPriceItem.md) | The tokens to be fetched | 

## Example

```python
from moralis_evm.models.get_multiple_token_prices_dto import GetMultipleTokenPricesDto

# TODO update the JSON string below
json = "{}"
# create an instance of GetMultipleTokenPricesDto from a JSON string
get_multiple_token_prices_dto_instance = GetMultipleTokenPricesDto.from_json(json)
# print the JSON string representation of the object
print(GetMultipleTokenPricesDto.to_json())

# convert the object into a dict
get_multiple_token_prices_dto_dict = get_multiple_token_prices_dto_instance.to_dict()
# create an instance of GetMultipleTokenPricesDto from a dict
get_multiple_token_prices_dto_from_dict = GetMultipleTokenPricesDto.from_dict(get_multiple_token_prices_dto_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


