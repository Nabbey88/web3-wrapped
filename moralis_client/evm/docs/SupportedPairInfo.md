# SupportedPairInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**exchange_address** | **str** |  | [optional] 
**exchange_name** | **str** |  | [optional] 
**exchange_logo** | **str** |  | [optional] 
**pair_label** | **str** |  | [optional] 
**pair_address** | **str** |  | [optional] 
**usd_price** | **str** |  | [optional] 
**usd_price24hr_percent_change** | **str** |  | [optional] 
**usd_price24hr_usd_change** | **str** |  | [optional] 
**liquidity_usd** | **str** |  | [optional] 
**inactive_pair** | **str** |  Pool with 1M TLV and 0 volume for the past 24h are consider inactive | [optional] 
**base_token** | **str** |  | [optional] 
**quote_token** | **str** |  | [optional] 
**volume_24h_native** | **float** |  | [optional] 
**volume_24h_usd** | **float** |  | [optional] 
**pair** | [**List[SupportedPairTokenInfo]**](SupportedPairTokenInfo.md) |  | [optional] 

## Example

```python
from moralis_evm.models.supported_pair_info import SupportedPairInfo

# TODO update the JSON string below
json = "{}"
# create an instance of SupportedPairInfo from a JSON string
supported_pair_info_instance = SupportedPairInfo.from_json(json)
# print the JSON string representation of the object
print(SupportedPairInfo.to_json())

# convert the object into a dict
supported_pair_info_dict = supported_pair_info_instance.to_dict()
# create an instance of SupportedPairInfo from a dict
supported_pair_info_from_dict = SupportedPairInfo.from_dict(supported_pair_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


