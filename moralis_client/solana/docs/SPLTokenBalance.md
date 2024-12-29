# SPLTokenBalance


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**associated_token_address** | **str** |  | 
**mint** | **str** |  | 
**name** | **str** |  | 
**symbol** | **str** |  | 
**amount** | **str** |  | 
**amount_raw** | **str** |  | 
**decimals** | **float** |  | 

## Example

```python
from moralis_solana.models.spl_token_balance import SPLTokenBalance

# TODO update the JSON string below
json = "{}"
# create an instance of SPLTokenBalance from a JSON string
spl_token_balance_instance = SPLTokenBalance.from_json(json)
# print the JSON string representation of the object
print(SPLTokenBalance.to_json())

# convert the object into a dict
spl_token_balance_dict = spl_token_balance_instance.to_dict()
# create an instance of SPLTokenBalance from a dict
spl_token_balance_from_dict = SPLTokenBalance.from_dict(spl_token_balance_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


