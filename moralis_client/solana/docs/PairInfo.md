# PairInfo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**token_address** | **str** |  | 
**token_name** | **str** |  | 
**token_symbol** | **str** |  | 
**token_logo** | **str** |  | 
**token_decimals** | **str** |  | 
**pair_token_type** | **str** |  | 
**liquidity_usd** | **float** |  | 

## Example

```python
from moralis_solana.models.pair_info import PairInfo

# TODO update the JSON string below
json = "{}"
# create an instance of PairInfo from a JSON string
pair_info_instance = PairInfo.from_json(json)
# print the JSON string representation of the object
print(PairInfo.to_json())

# convert the object into a dict
pair_info_dict = pair_info_instance.to_dict()
# create an instance of PairInfo from a dict
pair_info_from_dict = PairInfo.from_dict(pair_info_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


