# TokenHolderSummaryHolderByAcquisition


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**swap** | **float** | Number of wallets with first interaction as a swap | 
**transfer** | **float** | Number of wallets with first interaction as a transfer | [optional] 
**airdrop** | **float** | Number of wallets with first interaction as a airdrop | [optional] 

## Example

```python
from moralis_evm.models.token_holder_summary_holder_by_acquisition import TokenHolderSummaryHolderByAcquisition

# TODO update the JSON string below
json = "{}"
# create an instance of TokenHolderSummaryHolderByAcquisition from a JSON string
token_holder_summary_holder_by_acquisition_instance = TokenHolderSummaryHolderByAcquisition.from_json(json)
# print the JSON string representation of the object
print(TokenHolderSummaryHolderByAcquisition.to_json())

# convert the object into a dict
token_holder_summary_holder_by_acquisition_dict = token_holder_summary_holder_by_acquisition_instance.to_dict()
# create an instance of TokenHolderSummaryHolderByAcquisition from a dict
token_holder_summary_holder_by_acquisition_from_dict = TokenHolderSummaryHolderByAcquisition.from_dict(token_holder_summary_holder_by_acquisition_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


