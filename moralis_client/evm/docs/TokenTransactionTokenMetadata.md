# TokenTransactionTokenMetadata


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**address** | **str** | The address of the token | 
**name** | **str** | The name of the token | 
**symbol** | **str** | The symbol of the token | 
**logo** | **str** | The URL of the token&#39;s logo | 
**amount** | **str** | The amount of the token | 
**usd_price** | **float** | The amount of the token | 
**usd_amount** | **float** | The amount of the token | 

## Example

```python
from moralis_evm.models.token_transaction_token_metadata import TokenTransactionTokenMetadata

# TODO update the JSON string below
json = "{}"
# create an instance of TokenTransactionTokenMetadata from a JSON string
token_transaction_token_metadata_instance = TokenTransactionTokenMetadata.from_json(json)
# print the JSON string representation of the object
print(TokenTransactionTokenMetadata.to_json())

# convert the object into a dict
token_transaction_token_metadata_dict = token_transaction_token_metadata_instance.to_dict()
# create an instance of TokenTransactionTokenMetadata from a dict
token_transaction_token_metadata_from_dict = TokenTransactionTokenMetadata.from_dict(token_transaction_token_metadata_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


