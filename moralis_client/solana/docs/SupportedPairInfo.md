# SupportedPairInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**exchange_address** | **str** |  | 
**exchange_name** | **str** |  | 
**exchange_logo** | **str** |  | 
**pair_address** | **str** |  | 
**pair_label** | **str** |  | 
**usd_price** | **float** |  | 
**usd_price24hr_percent_change** | **float** |  | 
**usd_price24hr_usd_change** | **float** |  | 
**volume24hr_native** | **float** |  | 
**volume24hr_usd** | **float** |  | 
**liquidity_usd** | **float** |  | 
**inactive_pair** | **bool** |  | 
**base_token** | **str** |  | 
**quote_token** | **str** |  | 
**pair** | [**List[PairInfo]**](PairInfo.md) |  | 

## Example

```python
from moralis_solana.models.supported_pair_info import SupportedPairInfo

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


