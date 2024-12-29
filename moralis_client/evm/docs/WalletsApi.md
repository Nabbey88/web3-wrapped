# moralis_evm.WalletsApi

All URIs are relative to *https://deep-index.moralis.io/api/v2.2*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_defi_positions_by_protocol**](WalletsApi.md#get_defi_positions_by_protocol) | **GET** /wallets/{address}/defi/{protocol}/positions | Get detailed defi positions by protocol for a wallet
[**get_defi_positions_summary**](WalletsApi.md#get_defi_positions_summary) | **GET** /wallets/{address}/defi/positions | Get the positions summary of a wallet
[**get_defi_summary**](WalletsApi.md#get_defi_summary) | **GET** /wallets/{address}/defi/summary | Get the defi summary of a wallet
[**get_swaps_by_wallet_address**](WalletsApi.md#get_swaps_by_wallet_address) | **GET** /wallets/{address}/swaps | Get swap transactions by wallet address.
[**get_wallet_active_chains**](WalletsApi.md#get_wallet_active_chains) | **GET** /wallets/{address}/chains | Get the wallet active chains
[**get_wallet_approvals**](WalletsApi.md#get_wallet_approvals) | **GET** /wallets/{address}/approvals | Get ERC20 approvals by wallet
[**get_wallet_history**](WalletsApi.md#get_wallet_history) | **GET** /wallets/{address}/history | Get complete history of wallets
[**get_wallet_net_worth**](WalletsApi.md#get_wallet_net_worth) | **GET** /wallets/{address}/net-worth | Get wallet net worth
[**get_wallet_profitability**](WalletsApi.md#get_wallet_profitability) | **GET** /wallets/{address}/profitability | Get Wallet Profitability
[**get_wallet_profitability_summary**](WalletsApi.md#get_wallet_profitability_summary) | **GET** /wallets/{address}/profitability/summary | Get Wallet Profitability Summary
[**get_wallet_stats**](WalletsApi.md#get_wallet_stats) | **GET** /wallets/{address}/stats | Get the wallet stats
[**get_wallet_token_balances_price**](WalletsApi.md#get_wallet_token_balances_price) | **GET** /wallets/{address}/tokens | Get ERC20 token balances with prices by wallet


# **get_defi_positions_by_protocol**
> GetDefiPositionsByProtocol200Response get_defi_positions_by_protocol(address, protocol, chain=chain)

Get detailed defi positions by protocol for a wallet

Get the detailed defi positions by protocol for a wallet address.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.defi_protocol_list import DefiProtocolList
from moralis_evm.models.get_defi_positions_by_protocol200_response import GetDefiPositionsByProtocol200Response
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
    api_instance = moralis_evm.WalletsApi(api_client)
    address = 'address_example' # str | Wallet address
    protocol = uniswap-v3 # DefiProtocolList | The protocol to query (default to uniswap-v3)
    chain = eth # ChainList | The chain to query (optional) (default to eth)

    try:
        # Get detailed defi positions by protocol for a wallet
        api_response = api_instance.get_defi_positions_by_protocol(address, protocol, chain=chain)
        print("The response of WalletsApi->get_defi_positions_by_protocol:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WalletsApi->get_defi_positions_by_protocol: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| Wallet address | 
 **protocol** | [**DefiProtocolList**](.md)| The protocol to query | [default to uniswap-v3]
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]

### Return type

[**GetDefiPositionsByProtocol200Response**](GetDefiPositionsByProtocol200Response.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the defi positions by protocol for the wallet address. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_defi_positions_summary**
> List[DefiPositionSummaryResponse] get_defi_positions_summary(address, chain=chain)

Get the positions summary of a wallet

Get the positions summary of a wallet address.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.defi_position_summary_response import DefiPositionSummaryResponse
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
    api_instance = moralis_evm.WalletsApi(api_client)
    address = 'address_example' # str | Wallet address
    chain = eth # ChainList | The chain to query (optional) (default to eth)

    try:
        # Get the positions summary of a wallet
        api_response = api_instance.get_defi_positions_summary(address, chain=chain)
        print("The response of WalletsApi->get_defi_positions_summary:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WalletsApi->get_defi_positions_summary: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| Wallet address | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]

### Return type

[**List[DefiPositionSummaryResponse]**](DefiPositionSummaryResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns all defi positions for the wallet address. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_defi_summary**
> WalletDefiSummary get_defi_summary(address, chain=chain)

Get the defi summary of a wallet

Get the defi summary of a wallet address.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.wallet_defi_summary import WalletDefiSummary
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
    api_instance = moralis_evm.WalletsApi(api_client)
    address = 'address_example' # str | Wallet address
    chain = eth # ChainList | The chain to query (optional) (default to eth)

    try:
        # Get the defi summary of a wallet
        api_response = api_instance.get_defi_summary(address, chain=chain)
        print("The response of WalletsApi->get_defi_summary:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WalletsApi->get_defi_summary: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| Wallet address | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]

### Return type

[**WalletDefiSummary**](WalletDefiSummary.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the defi summary for the wallet address. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_swaps_by_wallet_address**
> GetSwapsByWalletAddressResponse get_swaps_by_wallet_address(address, chain=chain, token_address=token_address, cursor=cursor, limit=limit, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, order=order, transaction_types=transaction_types)

Get swap transactions by wallet address.

Get all swap related transactions (buy, sell)

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.get_swaps_by_wallet_address_response import GetSwapsByWalletAddressResponse
from moralis_evm.models.order_list import OrderList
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
    api_instance = moralis_evm.WalletsApi(api_client)
    address = '0xcB1C1FdE09f811B294172696404e88E658659905' # str | The wallet address token-transactions are to be retrieved for.
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    token_address = '0x9f8f72aa9304c8b593d555f12ef6589cc3a579a2' # str | The token address to get transaction for (optional) (optional)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)
    limit = 56 # int | The desired page size of the result. (optional)
    from_block = 56 # int | The minimum block number from which to get the token transactions * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_block = 'to_block_example' # str | The block number to get the token transactions from (optional)
    from_date = 'from_date_example' # str | The start date from which to get the token transactions (format in seconds or datestring accepted by momentjs) * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_date = 'to_date_example' # str | The end date from which to get the token transactions (format in seconds or datestring accepted by momentjs) * Provide the param 'to_block' or 'to_date' * If 'to_date' and 'to_block' are provided, 'to_block' will be used.  (optional)
    order = DESC # OrderList | The order of the result, in ascending (ASC) or descending (DESC) (optional) (default to DESC)
    transaction_types = 'transaction_types_example' # str | Array of transaction types. Allowed values are 'buy', 'sell'. (optional)

    try:
        # Get swap transactions by wallet address.
        api_response = api_instance.get_swaps_by_wallet_address(address, chain=chain, token_address=token_address, cursor=cursor, limit=limit, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, order=order, transaction_types=transaction_types)
        print("The response of WalletsApi->get_swaps_by_wallet_address:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WalletsApi->get_swaps_by_wallet_address: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The wallet address token-transactions are to be retrieved for. | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **token_address** | **str**| The token address to get transaction for (optional) | [optional] 
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 
 **limit** | **int**| The desired page size of the result. | [optional] 
 **from_block** | **int**| The minimum block number from which to get the token transactions * Provide the param &#39;from_block&#39; or &#39;from_date&#39; * If &#39;from_date&#39; and &#39;from_block&#39; are provided, &#39;from_block&#39; will be used.  | [optional] 
 **to_block** | **str**| The block number to get the token transactions from | [optional] 
 **from_date** | **str**| The start date from which to get the token transactions (format in seconds or datestring accepted by momentjs) * Provide the param &#39;from_block&#39; or &#39;from_date&#39; * If &#39;from_date&#39; and &#39;from_block&#39; are provided, &#39;from_block&#39; will be used.  | [optional] 
 **to_date** | **str**| The end date from which to get the token transactions (format in seconds or datestring accepted by momentjs) * Provide the param &#39;to_block&#39; or &#39;to_date&#39; * If &#39;to_date&#39; and &#39;to_block&#39; are provided, &#39;to_block&#39; will be used.  | [optional] 
 **order** | [**OrderList**](.md)| The order of the result, in ascending (ASC) or descending (DESC) | [optional] [default to DESC]
 **transaction_types** | **str**| Array of transaction types. Allowed values are &#39;buy&#39;, &#39;sell&#39;. | [optional] 

### Return type

[**GetSwapsByWalletAddressResponse**](GetSwapsByWalletAddressResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns swap transactions by wallet address. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_wallet_active_chains**
> WalletActiveChains get_wallet_active_chains(address, chains=chains)

Get the wallet active chains

Get the active chains for a wallet address.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.wallet_active_chains import WalletActiveChains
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
    api_instance = moralis_evm.WalletsApi(api_client)
    address = 'address_example' # str | Wallet address
    chains = [moralis_evm.ChainList()] # List[ChainList] | The chains to query (optional)

    try:
        # Get the wallet active chains
        api_response = api_instance.get_wallet_active_chains(address, chains=chains)
        print("The response of WalletsApi->get_wallet_active_chains:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WalletsApi->get_wallet_active_chains: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| Wallet address | 
 **chains** | [**List[ChainList]**](ChainList.md)| The chains to query | [optional] 

### Return type

[**WalletActiveChains**](WalletActiveChains.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the active chains for the wallet address. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_wallet_approvals**
> WalletApprovals get_wallet_approvals(address, chain=chain, limit=limit, cursor=cursor)

Get ERC20 approvals by wallet

Retrieve active ERC20 token approvals for the specified wallet address

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.wallet_approvals import WalletApprovals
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
    api_instance = moralis_evm.WalletsApi(api_client)
    address = '0xcB1C1FdE09f811B294172696404e88E658659905' # str | The wallet address from which to retrieve active ERC20 token approvals
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    limit = 56 # int | The desired page size of the result. (optional)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)

    try:
        # Get ERC20 approvals by wallet
        api_response = api_instance.get_wallet_approvals(address, chain=chain, limit=limit, cursor=cursor)
        print("The response of WalletsApi->get_wallet_approvals:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WalletsApi->get_wallet_approvals: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The wallet address from which to retrieve active ERC20 token approvals | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **limit** | **int**| The desired page size of the result. | [optional] 
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 

### Return type

[**WalletApprovals**](WalletApprovals.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns active ERC20 token approvals for the specified wallet address |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_wallet_history**
> WalletHistory get_wallet_history(address, chain=chain, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, include_internal_transactions=include_internal_transactions, nft_metadata=nft_metadata, cursor=cursor, order=order, limit=limit)

Get complete history of wallets

Get the complete history of a wallet

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.order_list import OrderList
from moralis_evm.models.wallet_history import WalletHistory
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
    api_instance = moralis_evm.WalletsApi(api_client)
    address = '0xcB1C1FdE09f811B294172696404e88E658659905' # str | The address of the wallet
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    from_block = 56 # int | The minimum block number from which to get the transactions * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_block = 56 # int | The maximum block number from which to get the transactions. * Provide the param 'to_block' or 'to_date' * If 'to_date' and 'to_block' are provided, 'to_block' will be used.  (optional)
    from_date = 'from_date_example' # str | The start date from which to get the transactions (format in seconds or datestring accepted by momentjs) * Provide the param 'from_block' or 'from_date' * If 'from_date' and 'from_block' are provided, 'from_block' will be used.  (optional)
    to_date = 'to_date_example' # str | Get the transactions up to this date (format in seconds or datestring accepted by momentjs) * Provide the param 'to_block' or 'to_date' * If 'to_date' and 'to_block' are provided, 'to_block' will be used.  (optional)
    include_internal_transactions = True # bool | If the result should contain the internal transactions. (optional)
    nft_metadata = True # bool | If the result should contain the nft metadata. (optional)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)
    order = DESC # OrderList | The order of the result, in ascending (ASC) or descending (DESC) (optional) (default to DESC)
    limit = 56 # int | The desired page size of the result. (optional)

    try:
        # Get complete history of wallets
        api_response = api_instance.get_wallet_history(address, chain=chain, from_block=from_block, to_block=to_block, from_date=from_date, to_date=to_date, include_internal_transactions=include_internal_transactions, nft_metadata=nft_metadata, cursor=cursor, order=order, limit=limit)
        print("The response of WalletsApi->get_wallet_history:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WalletsApi->get_wallet_history: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address of the wallet | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **from_block** | **int**| The minimum block number from which to get the transactions * Provide the param &#39;from_block&#39; or &#39;from_date&#39; * If &#39;from_date&#39; and &#39;from_block&#39; are provided, &#39;from_block&#39; will be used.  | [optional] 
 **to_block** | **int**| The maximum block number from which to get the transactions. * Provide the param &#39;to_block&#39; or &#39;to_date&#39; * If &#39;to_date&#39; and &#39;to_block&#39; are provided, &#39;to_block&#39; will be used.  | [optional] 
 **from_date** | **str**| The start date from which to get the transactions (format in seconds or datestring accepted by momentjs) * Provide the param &#39;from_block&#39; or &#39;from_date&#39; * If &#39;from_date&#39; and &#39;from_block&#39; are provided, &#39;from_block&#39; will be used.  | [optional] 
 **to_date** | **str**| Get the transactions up to this date (format in seconds or datestring accepted by momentjs) * Provide the param &#39;to_block&#39; or &#39;to_date&#39; * If &#39;to_date&#39; and &#39;to_block&#39; are provided, &#39;to_block&#39; will be used.  | [optional] 
 **include_internal_transactions** | **bool**| If the result should contain the internal transactions. | [optional] 
 **nft_metadata** | **bool**| If the result should contain the nft metadata. | [optional] 
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 
 **order** | [**OrderList**](.md)| The order of the result, in ascending (ASC) or descending (DESC) | [optional] [default to DESC]
 **limit** | **int**| The desired page size of the result. | [optional] 

### Return type

[**WalletHistory**](WalletHistory.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns wallet history of a wallet address |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_wallet_net_worth**
> NetWorthResult get_wallet_net_worth(address, chains=chains, exclude_spam=exclude_spam, exclude_unverified_contracts=exclude_unverified_contracts, max_token_inactivity=max_token_inactivity, min_pair_side_liquidity_usd=min_pair_side_liquidity_usd)

Get wallet net worth

Get the net worth of a wallet in USD. We recommend to filter out spam tokens and unverified contracts to get a more accurate result.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.net_worth_result import NetWorthResult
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
    api_instance = moralis_evm.WalletsApi(api_client)
    address = '0xcB1C1FdE09f811B294172696404e88E658659905' # str | The wallet address
    chains = [moralis_evm.ChainList()] # List[ChainList] | The chains to query (optional)
    exclude_spam = False # bool | Exclude spam tokens from the result (optional) (default to False)
    exclude_unverified_contracts = False # bool | Exclude unverified contracts from the result (optional) (default to False)
    max_token_inactivity = 3.4 # float | Exclude tokens inactive for more than the given amount of days (optional)
    min_pair_side_liquidity_usd = 3.4 # float | Exclude tokens with liquidity less than the specified amount in USD. This parameter refers to the liquidity on a single side of the pair. (optional)

    try:
        # Get wallet net worth
        api_response = api_instance.get_wallet_net_worth(address, chains=chains, exclude_spam=exclude_spam, exclude_unverified_contracts=exclude_unverified_contracts, max_token_inactivity=max_token_inactivity, min_pair_side_liquidity_usd=min_pair_side_liquidity_usd)
        print("The response of WalletsApi->get_wallet_net_worth:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WalletsApi->get_wallet_net_worth: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The wallet address | 
 **chains** | [**List[ChainList]**](ChainList.md)| The chains to query | [optional] 
 **exclude_spam** | **bool**| Exclude spam tokens from the result | [optional] [default to False]
 **exclude_unverified_contracts** | **bool**| Exclude unverified contracts from the result | [optional] [default to False]
 **max_token_inactivity** | **float**| Exclude tokens inactive for more than the given amount of days | [optional] 
 **min_pair_side_liquidity_usd** | **float**| Exclude tokens with liquidity less than the specified amount in USD. This parameter refers to the liquidity on a single side of the pair. | [optional] 

### Return type

[**NetWorthResult**](NetWorthResult.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the net worth of a wallet in USD |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_wallet_profitability**
> WalletProfitabilityResponse get_wallet_profitability(address, days=days, chain=chain, token_addresses=token_addresses)

Get Wallet Profitability

Retrieves profitability information for a specific wallet address. Can be filtered by one or more tokens.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.discovery_api_chains_list import DiscoveryApiChainsList
from moralis_evm.models.wallet_profitability_response import WalletProfitabilityResponse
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
    api_instance = moralis_evm.WalletsApi(api_client)
    address = 'address_example' # str | The wallet address for which profitability is to be retrieved.
    days = 'days_example' # str | Timeframe in days for which profitability is calculated, Options include 'all', '7', '30', '60', '90' default is 'all'. (optional)
    chain = moralis_evm.DiscoveryApiChainsList() # DiscoveryApiChainsList | The chain to query (optional)
    token_addresses = ['token_addresses_example'] # List[str] | The token addresses list to filter the result with (optional)

    try:
        # Get Wallet Profitability
        api_response = api_instance.get_wallet_profitability(address, days=days, chain=chain, token_addresses=token_addresses)
        print("The response of WalletsApi->get_wallet_profitability:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WalletsApi->get_wallet_profitability: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The wallet address for which profitability is to be retrieved. | 
 **days** | **str**| Timeframe in days for which profitability is calculated, Options include &#39;all&#39;, &#39;7&#39;, &#39;30&#39;, &#39;60&#39;, &#39;90&#39; default is &#39;all&#39;. | [optional] 
 **chain** | [**DiscoveryApiChainsList**](.md)| The chain to query | [optional] 
 **token_addresses** | [**List[str]**](str.md)| The token addresses list to filter the result with | [optional] 

### Return type

[**WalletProfitabilityResponse**](WalletProfitabilityResponse.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful response with profitability data. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_wallet_profitability_summary**
> GetWalletProfitabilitySummary200Response get_wallet_profitability_summary(address, days=days, chain=chain)

Get Wallet Profitability Summary

Retrieves a summary of wallet profitability based on specified parameters including optional token addresses.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.discovery_api_chains_list import DiscoveryApiChainsList
from moralis_evm.models.get_wallet_profitability_summary200_response import GetWalletProfitabilitySummary200Response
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
    api_instance = moralis_evm.WalletsApi(api_client)
    address = 'address_example' # str | The wallet address for which profitability summary is to be retrieved.
    days = 'days_example' # str | Timeframe in days for the profitability summary. Options include 'all', '7', '30', '60', '90' default is 'all'. (optional)
    chain = moralis_evm.DiscoveryApiChainsList() # DiscoveryApiChainsList | The chain to query (optional)

    try:
        # Get Wallet Profitability Summary
        api_response = api_instance.get_wallet_profitability_summary(address, days=days, chain=chain)
        print("The response of WalletsApi->get_wallet_profitability_summary:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WalletsApi->get_wallet_profitability_summary: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The wallet address for which profitability summary is to be retrieved. | 
 **days** | **str**| Timeframe in days for the profitability summary. Options include &#39;all&#39;, &#39;7&#39;, &#39;30&#39;, &#39;60&#39;, &#39;90&#39; default is &#39;all&#39;. | [optional] 
 **chain** | [**DiscoveryApiChainsList**](.md)| The chain to query | [optional] 

### Return type

[**GetWalletProfitabilitySummary200Response**](GetWalletProfitabilitySummary200Response.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful response with the profitability summary. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_wallet_stats**
> WalletStat get_wallet_stats(address, chain=chain)

Get the wallet stats

Get the stats for a wallet address.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.wallet_stat import WalletStat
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
    api_instance = moralis_evm.WalletsApi(api_client)
    address = 'address_example' # str | Wallet address
    chain = eth # ChainList | The chain to query (optional) (default to eth)

    try:
        # Get the wallet stats
        api_response = api_instance.get_wallet_stats(address, chain=chain)
        print("The response of WalletsApi->get_wallet_stats:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WalletsApi->get_wallet_stats: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| Wallet address | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]

### Return type

[**WalletStat**](WalletStat.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the stats for the wallet address. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_wallet_token_balances_price**
> Erc20TokenBalanceWithPriceResult get_wallet_token_balances_price(address, chain=chain, to_block=to_block, token_addresses=token_addresses, exclude_spam=exclude_spam, exclude_unverified_contracts=exclude_unverified_contracts, cursor=cursor, limit=limit, exclude_native=exclude_native, max_token_inactivity=max_token_inactivity, min_pair_side_liquidity_usd=min_pair_side_liquidity_usd)

Get ERC20 token balances with prices by wallet

Get token balances for a specific wallet address and their token prices in USD.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.chain_list import ChainList
from moralis_evm.models.erc20_token_balance_with_price_result import Erc20TokenBalanceWithPriceResult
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
    api_instance = moralis_evm.WalletsApi(api_client)
    address = '0xcB1C1FdE09f811B294172696404e88E658659905' # str | The address from which token balances will be checked
    chain = eth # ChainList | The chain to query (optional) (default to eth)
    to_block = 3.4 # float | The block number up to which the balances will be checked. (optional)
    token_addresses = ['token_addresses_example'] # List[str] | The addresses to get balances for (optional) (optional)
    exclude_spam = False # bool | Exclude spam tokens from the result (optional) (default to False)
    exclude_unverified_contracts = False # bool | Exclude unverified contracts from the result (optional) (default to False)
    cursor = 'cursor_example' # str | The cursor returned in the previous response (used for getting the next page). (optional)
    limit = 56 # int | The desired page size of the result. (optional)
    exclude_native = False # bool | Exclude native balance from the result (optional) (default to False)
    max_token_inactivity = 3.4 # float | Exclude tokens inactive for more than the given amount of days (optional)
    min_pair_side_liquidity_usd = 3.4 # float | Exclude tokens with liquidity less than the specified amount in USD. This parameter refers to the liquidity on a single side of the pair. (optional)

    try:
        # Get ERC20 token balances with prices by wallet
        api_response = api_instance.get_wallet_token_balances_price(address, chain=chain, to_block=to_block, token_addresses=token_addresses, exclude_spam=exclude_spam, exclude_unverified_contracts=exclude_unverified_contracts, cursor=cursor, limit=limit, exclude_native=exclude_native, max_token_inactivity=max_token_inactivity, min_pair_side_liquidity_usd=min_pair_side_liquidity_usd)
        print("The response of WalletsApi->get_wallet_token_balances_price:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling WalletsApi->get_wallet_token_balances_price: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address from which token balances will be checked | 
 **chain** | [**ChainList**](.md)| The chain to query | [optional] [default to eth]
 **to_block** | **float**| The block number up to which the balances will be checked. | [optional] 
 **token_addresses** | [**List[str]**](str.md)| The addresses to get balances for (optional) | [optional] 
 **exclude_spam** | **bool**| Exclude spam tokens from the result | [optional] [default to False]
 **exclude_unverified_contracts** | **bool**| Exclude unverified contracts from the result | [optional] [default to False]
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 
 **limit** | **int**| The desired page size of the result. | [optional] 
 **exclude_native** | **bool**| Exclude native balance from the result | [optional] [default to False]
 **max_token_inactivity** | **float**| Exclude tokens inactive for more than the given amount of days | [optional] 
 **min_pair_side_liquidity_usd** | **float**| Exclude tokens with liquidity less than the specified amount in USD. This parameter refers to the liquidity on a single side of the pair. | [optional] 

### Return type

[**Erc20TokenBalanceWithPriceResult**](Erc20TokenBalanceWithPriceResult.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns token balances with prices for a specific address |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

