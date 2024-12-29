# moralis_solana.AccountApi

All URIs are relative to *https://solana-gateway.moralis.io*

Method | HTTP request | Description
------------- | ------------- | -------------
[**balance**](AccountApi.md#balance) | **GET** /account/{network}/{address}/balance | Get native balance by wallet
[**get_nfts**](AccountApi.md#get_nfts) | **GET** /account/{network}/{address}/nft | Get NFTs by wallet
[**get_portfolio**](AccountApi.md#get_portfolio) | **GET** /account/{network}/{address}/portfolio | Gets portfolio by wallet
[**get_spl**](AccountApi.md#get_spl) | **GET** /account/{network}/{address}/tokens | Get token balance by wallet
[**get_swaps_by_wallet_address**](AccountApi.md#get_swaps_by_wallet_address) | **GET** /account/{network}/{walletAddress}/swaps | Get all swap related transactions (buy, sell) for a specific wallet address.


# **balance**
> NativeBalance balance(network, address)

Get native balance by wallet

Gets the native balance owned by a given network and address.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_solana
from moralis_solana.models.native_balance import NativeBalance
from moralis_solana.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://solana-gateway.moralis.io
# See configuration.py for a list of all supported configuration parameters.
configuration = moralis_solana.Configuration(
    host = "https://solana-gateway.moralis.io"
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
with moralis_solana.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = moralis_solana.AccountApi(api_client)
    network = mainnet # str | The network to query (default to mainnet)
    address = 'address_example' # str | The address for which the native balance will be checked

    try:
        # Get native balance by wallet
        api_response = api_instance.balance(network, address)
        print("The response of AccountApi->balance:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountApi->balance: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **network** | **str**| The network to query | [default to mainnet]
 **address** | **str**| The address for which the native balance will be checked | 

### Return type

[**NativeBalance**](NativeBalance.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**400** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_nfts**
> List[SPLNFT] get_nfts(network, address)

Get NFTs by wallet

Gets NFTs owned by a given network and address.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_solana
from moralis_solana.models.splnft import SPLNFT
from moralis_solana.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://solana-gateway.moralis.io
# See configuration.py for a list of all supported configuration parameters.
configuration = moralis_solana.Configuration(
    host = "https://solana-gateway.moralis.io"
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
with moralis_solana.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = moralis_solana.AccountApi(api_client)
    network = mainnet # str | The network to query (default to mainnet)
    address = 'address_example' # str | The address of the contract

    try:
        # Get NFTs by wallet
        api_response = api_instance.get_nfts(network, address)
        print("The response of AccountApi->get_nfts:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountApi->get_nfts: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **network** | **str**| The network to query | [default to mainnet]
 **address** | **str**| The address of the contract | 

### Return type

[**List[SPLNFT]**](SPLNFT.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**400** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_portfolio**
> Portfolio get_portfolio(network, address)

Gets portfolio by wallet

Gets the portfolio for a given network and address.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_solana
from moralis_solana.models.portfolio import Portfolio
from moralis_solana.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://solana-gateway.moralis.io
# See configuration.py for a list of all supported configuration parameters.
configuration = moralis_solana.Configuration(
    host = "https://solana-gateway.moralis.io"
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
with moralis_solana.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = moralis_solana.AccountApi(api_client)
    network = mainnet # str | The network to query (default to mainnet)
    address = 'address_example' # str | The wallet address

    try:
        # Gets portfolio by wallet
        api_response = api_instance.get_portfolio(network, address)
        print("The response of AccountApi->get_portfolio:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountApi->get_portfolio: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **network** | **str**| The network to query | [default to mainnet]
 **address** | **str**| The wallet address | 

### Return type

[**Portfolio**](Portfolio.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**400** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_spl**
> List[SPLTokenBalance] get_spl(network, address)

Get token balance by wallet

Gets the token balances owned by a given network and address.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_solana
from moralis_solana.models.spl_token_balance import SPLTokenBalance
from moralis_solana.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://solana-gateway.moralis.io
# See configuration.py for a list of all supported configuration parameters.
configuration = moralis_solana.Configuration(
    host = "https://solana-gateway.moralis.io"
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
with moralis_solana.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = moralis_solana.AccountApi(api_client)
    network = mainnet # str | The network to query (default to mainnet)
    address = 'address_example' # str | The address for which token balances will be checked

    try:
        # Get token balance by wallet
        api_response = api_instance.get_spl(network, address)
        print("The response of AccountApi->get_spl:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountApi->get_spl: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **network** | **str**| The network to query | [default to mainnet]
 **address** | **str**| The address for which token balances will be checked | 

### Return type

[**List[SPLTokenBalance]**](SPLTokenBalance.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**400** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_swaps_by_wallet_address**
> GetSwapsByWalletAddressResponseDto get_swaps_by_wallet_address(network, wallet_address, from_date=from_date, to_date=to_date, cursor=cursor, limit=limit, order=order, transaction_types=transaction_types, token_address=token_address)

Get all swap related transactions (buy, sell) for a specific wallet address.

Get all swap related transactions (buy, sell) for a specific wallet address.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_solana
from moralis_solana.models.get_swaps_by_wallet_address_response_dto import GetSwapsByWalletAddressResponseDto
from moralis_solana.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to https://solana-gateway.moralis.io
# See configuration.py for a list of all supported configuration parameters.
configuration = moralis_solana.Configuration(
    host = "https://solana-gateway.moralis.io"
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
with moralis_solana.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = moralis_solana.AccountApi(api_client)
    network = mainnet # str | The network to query (default to mainnet)
    wallet_address = 'wallet_address_example' # str | The address of the wallet
    from_date = 'from_date_example' # str | The starting date (format in seconds or datestring accepted by momentjs) (optional)
    to_date = 'to_date_example' # str | The ending date (format in seconds or datestring accepted by momentjs) (optional)
    cursor = '' # str | The cursor returned in the previous response (used for getting the next page). (optional)
    limit = 100 # float | The limit of result per page (optional) (default to 100)
    order = DESC # str | The order of the results, in ascending (ASC) or descending (DESC). (optional) (default to DESC)
    transaction_types = 'buy,sell' # str | Transaction types to fetch. Possible values: 'buy','sell' or both separated by comma (optional) (default to 'buy,sell')
    token_address = 'token_address_example' # str | Token address to get transactions for (optional)

    try:
        # Get all swap related transactions (buy, sell) for a specific wallet address.
        api_response = api_instance.get_swaps_by_wallet_address(network, wallet_address, from_date=from_date, to_date=to_date, cursor=cursor, limit=limit, order=order, transaction_types=transaction_types, token_address=token_address)
        print("The response of AccountApi->get_swaps_by_wallet_address:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling AccountApi->get_swaps_by_wallet_address: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **network** | **str**| The network to query | [default to mainnet]
 **wallet_address** | **str**| The address of the wallet | 
 **from_date** | **str**| The starting date (format in seconds or datestring accepted by momentjs) | [optional] 
 **to_date** | **str**| The ending date (format in seconds or datestring accepted by momentjs) | [optional] 
 **cursor** | **str**| The cursor returned in the previous response (used for getting the next page). | [optional] 
 **limit** | **float**| The limit of result per page | [optional] [default to 100]
 **order** | **str**| The order of the results, in ascending (ASC) or descending (DESC). | [optional] [default to DESC]
 **transaction_types** | **str**| Transaction types to fetch. Possible values: &#39;buy&#39;,&#39;sell&#39; or both separated by comma | [optional] [default to &#39;buy,sell&#39;]
 **token_address** | **str**| Token address to get transactions for | [optional] 

### Return type

[**GetSwapsByWalletAddressResponseDto**](GetSwapsByWalletAddressResponseDto.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** |  |  -  |
**400** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

