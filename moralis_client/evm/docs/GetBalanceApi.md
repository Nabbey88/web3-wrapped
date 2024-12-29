# moralis_evm.GetBalanceApi

All URIs are relative to *https://deep-index.moralis.io/api/v2.2*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_wallet_token_balances**](GetBalanceApi.md#get_wallet_token_balances) | **GET** /{address}/erc20 | Get ERC20 token balance by wallet


# **get_wallet_token_balances**
> List[Erc20TokenBalance] get_wallet_token_balances(address, chain=chain, to_block=to_block, token_addresses=token_addresses, exclude_spam=exclude_spam)

Get ERC20 token balance by wallet

Get token balances for a specific wallet address.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.erc20_token_balance import Erc20TokenBalance
from moralis_evm.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://deep-index.moralis.io/api/v2.2
# See configuration.py for a list of all supported configuration parameters.
configuration = moralis_evm.Configuration(
    host = "https://deep-index.moralis.io/api/v2.2"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: ApiKeyAuth
configuration.api_key['ApiKeyAuth'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['ApiKeyAuth'] = 'Bearer'

# Enter a context with an instance of the API client
with moralis_evm.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = moralis_evm.GetBalanceApi(api_client)
    address = '0xcB1C1FdE09f811B294172696404e88E658659905' # str | The address from which token balances will be checked
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    to_block = 3.4 # float | The block number up to which the balances will be checked. (optional)
    token_addresses = ['token_addresses_example'] # List[str] | The addresses to get balances for (optional) (optional)
    exclude_spam = True # bool | Exclude spam tokens from the result (optional) (default to True)

    try:
        # Get ERC20 token balance by wallet
        api_response = api_instance.get_wallet_token_balances(address, chain=chain, to_block=to_block, token_addresses=token_addresses, exclude_spam=exclude_spam)
        print("The response of GetBalanceApi->get_wallet_token_balances:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling GetBalanceApi->get_wallet_token_balances: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address from which token balances will be checked | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **to_block** | **float**| The block number up to which the balances will be checked. | [optional] 
 **token_addresses** | [**List[str]**](str.md)| The addresses to get balances for (optional) | [optional] 
 **exclude_spam** | **bool**| Exclude spam tokens from the result | [optional] [default to True]

### Return type

[**List[Erc20TokenBalance]**](Erc20TokenBalance.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns token balances for a specific address |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

