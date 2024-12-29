# TokenDetails


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**address** | **str** |  | [optional] 
**address_label** | **str** |  | [optional] 
**token_name** | **str** |  | [optional] 
**token_logo** | **str** |  | [optional] 
**token_symbol** | **str** |  | [optional] 

## Example

```python
from moralis_evm.models.token_details import TokenDetails

# TODO update the JSON string below
json = "{}"
# create an instance of TokenDetails from a JSON string
token_details_instance = TokenDetails.from_json(json)
# print the JSON string representation of the object
print(TokenDetails.to_json())

# convert the object into a dict
token_details_dict = token_details_instance.to_dict()
# create an instance of TokenDetails from a dict
token_details_from_dict = TokenDetails.from_dict(token_details_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


