# TokenHolderCategory


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**whales** | **int** | Number of wallets in the category | 
**sharks** | **int** | Number of wallets in the category | 
**dolphins** | **int** | Number of wallets in the category | 
**fish** | **int** | Number of wallets in the category | 
**octopus** | **int** | Number of wallets in the category | 
**crab** | **int** | Number of wallets in the category | 
**shrimp** | **int** | Number of wallets in the category | 

## Example

```python
from moralis_evm.models.token_holder_category import TokenHolderCategory

# TODO update the JSON string below
json = "{}"
# create an instance of TokenHolderCategory from a JSON string
token_holder_category_instance = TokenHolderCategory.from_json(json)
# print the JSON string representation of the object
print(TokenHolderCategory.to_json())

# convert the object into a dict
token_holder_category_dict = token_holder_category_instance.to_dict()
# create an instance of TokenHolderCategory from a dict
token_holder_category_from_dict = TokenHolderCategory.from_dict(token_holder_category_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


