# SupportedPairTokenInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token_address** | **str** | The token address | [optional] 
**token_name** | **str** | The token name | [optional] 
**token_symbol** | **str** | The token symbol | [optional] 
**token_logo** | **str** | The token logo | [optional] 
**token_decimals** | **str** | The token decimals | [optional] 
**pair_token_type** | **str** |  | [optional] 
**liquidity_usd** | **str** |  | [optional] 

## Example

```python
from moralis_evm.models.supported_pair_token_info import SupportedPairTokenInfo

# TODO update the JSON string below
json = "{}"
# create an instance of SupportedPairTokenInfo from a JSON string
supported_pair_token_info_instance = SupportedPairTokenInfo.from_json(json)
# print the JSON string representation of the object
print(SupportedPairTokenInfo.to_json())

# convert the object into a dict
supported_pair_token_info_dict = supported_pair_token_info_instance.to_dict()
# create an instance of SupportedPairTokenInfo from a dict
supported_pair_token_info_from_dict = SupportedPairTokenInfo.from_dict(supported_pair_token_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


