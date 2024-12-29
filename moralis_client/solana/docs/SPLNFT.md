# SPLNFT


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**associated_token_address** | **str** |  | 
**mint** | **str** |  | 
**name** | **str** |  | 
**symbol** | **str** |  | 

## Example

```python
from moralis_solana.models.splnft import SPLNFT

# TODO update the JSON string below
json = "{}"
# create an instance of SPLNFT from a JSON string
splnft_instance = SPLNFT.from_json(json)
# print the JSON string representation of the object
print(SPLNFT.to_json())

# convert the object into a dict
splnft_dict = splnft_instance.to_dict()
# create an instance of SPLNFT from a dict
splnft_from_dict = SPLNFT.from_dict(splnft_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


