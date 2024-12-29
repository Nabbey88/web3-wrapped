# GetPairPrice200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**pair_address** | **str** |  | [optional] 
**pair_label** | **str** |  | [optional] 
**exchange** | **str** |  | [optional] 
**quote_price** | **str** |  | [optional] 
**price_usd** | **str** |  | [optional] 
**base_token** | [**Erc20Metadata**](Erc20Metadata.md) |  | [optional] 
**quote_token** | [**Erc20Metadata**](Erc20Metadata.md) |  | [optional] 

## Example

```python
from moralis_evm.models.get_pair_price200_response import GetPairPrice200Response

# TODO update the JSON string below
json = "{}"
# create an instance of GetPairPrice200Response from a JSON string
get_pair_price200_response_instance = GetPairPrice200Response.from_json(json)
# print the JSON string representation of the object
print(GetPairPrice200Response.to_json())

# convert the object into a dict
get_pair_price200_response_dict = get_pair_price200_response_instance.to_dict()
# create an instance of GetPairPrice200Response from a dict
get_pair_price200_response_from_dict = GetPairPrice200Response.from_dict(get_pair_price200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


