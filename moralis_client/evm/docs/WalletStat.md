# WalletStat


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**nfts** | **str** | The number of NFTs owned by a wallet | 
**collections** | **str** | The number of unique NFT collections owned by a wallet | 
**transactions** | [**WalletStatTransactions**](WalletStatTransactions.md) |  | 
**nft_transfers** | [**WalletStatNftTransfers**](WalletStatNftTransfers.md) |  | 
**token_transfers** | [**WalletStatTokenTransfers**](WalletStatTokenTransfers.md) |  | 

## Example

```python
from moralis_evm.models.wallet_stat import WalletStat

# TODO update the JSON string below
json = "{}"
# create an instance of WalletStat from a JSON string
wallet_stat_instance = WalletStat.from_json(json)
# print the JSON string representation of the object
print(WalletStat.to_json())

# convert the object into a dict
wallet_stat_dict = wallet_stat_instance.to_dict()
# create an instance of WalletStat from a dict
wallet_stat_from_dict = WalletStat.from_dict(wallet_stat_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


