# moralis_evm.MarketDataApi

All URIs are relative to *https://deep-index.moralis.io/api/v2.2*

Method | HTTP request | Description
------------- | ------------- | -------------
[**get_hottest_nft_collections_by_trading_volume**](MarketDataApi.md#get_hottest_nft_collections_by_trading_volume) | **GET** /market-data/nfts/hottest-collections | Get hottest NFT collections
[**get_top_crypto_currencies_by_market_cap**](MarketDataApi.md#get_top_crypto_currencies_by_market_cap) | **GET** /market-data/global/market-cap | Get top crypto currencies by market cap
[**get_top_crypto_currencies_by_trading_volume**](MarketDataApi.md#get_top_crypto_currencies_by_trading_volume) | **GET** /market-data/global/volume | Get top crypto currencies by trading volume
[**get_top_erc20_tokens_by_market_cap**](MarketDataApi.md#get_top_erc20_tokens_by_market_cap) | **GET** /market-data/erc20s/top-tokens | Get top ERC20 tokens
[**get_top_erc20_tokens_by_price_movers**](MarketDataApi.md#get_top_erc20_tokens_by_price_movers) | **GET** /market-data/erc20s/top-movers | Get top ERC20 tokens
[**get_top_nft_collections_by_market_cap**](MarketDataApi.md#get_top_nft_collections_by_market_cap) | **GET** /market-data/nfts/top-collections | Get top NFT collections


# **get_hottest_nft_collections_by_trading_volume**
> List[MarketDataHottestNFTCollectionByTradingVolumeInner] get_hottest_nft_collections_by_trading_volume()

Get hottest NFT collections

Get the hottest NFT collections by trading volume

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.market_data_hottest_nft_collection_by_trading_volume_inner import MarketDataHottestNFTCollectionByTradingVolumeInner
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
    api_instance = moralis_evm.MarketDataApi(api_client)

    try:
        # Get hottest NFT collections
        api_response = api_instance.get_hottest_nft_collections_by_trading_volume()
        print("The response of MarketDataApi->get_hottest_nft_collections_by_trading_volume:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MarketDataApi->get_hottest_nft_collections_by_trading_volume: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**List[MarketDataHottestNFTCollectionByTradingVolumeInner]**](MarketDataHottestNFTCollectionByTradingVolumeInner.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the hottest NFT collections by trading volume |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_top_crypto_currencies_by_market_cap**
> List[MarketDataTopCryptoCurrenciesByMarketCapInner] get_top_crypto_currencies_by_market_cap()

Get top crypto currencies by market cap

Get the top crypto currencies by market cap

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.market_data_top_crypto_currencies_by_market_cap_inner import MarketDataTopCryptoCurrenciesByMarketCapInner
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
    api_instance = moralis_evm.MarketDataApi(api_client)

    try:
        # Get top crypto currencies by market cap
        api_response = api_instance.get_top_crypto_currencies_by_market_cap()
        print("The response of MarketDataApi->get_top_crypto_currencies_by_market_cap:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MarketDataApi->get_top_crypto_currencies_by_market_cap: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**List[MarketDataTopCryptoCurrenciesByMarketCapInner]**](MarketDataTopCryptoCurrenciesByMarketCapInner.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the top crypto currencies by market cap |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_top_crypto_currencies_by_trading_volume**
> List[MarketDataTopCryptoCurrenciesByMarketCapInner] get_top_crypto_currencies_by_trading_volume()

Get top crypto currencies by trading volume

Get the top crypto currencies by trading volume

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.market_data_top_crypto_currencies_by_market_cap_inner import MarketDataTopCryptoCurrenciesByMarketCapInner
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
    api_instance = moralis_evm.MarketDataApi(api_client)

    try:
        # Get top crypto currencies by trading volume
        api_response = api_instance.get_top_crypto_currencies_by_trading_volume()
        print("The response of MarketDataApi->get_top_crypto_currencies_by_trading_volume:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MarketDataApi->get_top_crypto_currencies_by_trading_volume: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**List[MarketDataTopCryptoCurrenciesByMarketCapInner]**](MarketDataTopCryptoCurrenciesByMarketCapInner.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the top crypto currencies by trading volume |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_top_erc20_tokens_by_market_cap**
> List[MarketDataERC20TokenInner] get_top_erc20_tokens_by_market_cap()

Get top ERC20 tokens

Get the top ERC20 tokens by market cap

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.market_data_erc20_token_inner import MarketDataERC20TokenInner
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
    api_instance = moralis_evm.MarketDataApi(api_client)

    try:
        # Get top ERC20 tokens
        api_response = api_instance.get_top_erc20_tokens_by_market_cap()
        print("The response of MarketDataApi->get_top_erc20_tokens_by_market_cap:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MarketDataApi->get_top_erc20_tokens_by_market_cap: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**List[MarketDataERC20TokenInner]**](MarketDataERC20TokenInner.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the top ERC20 tokens by market cap |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_top_erc20_tokens_by_price_movers**
> MarketDataERC20TokensByPriceMovers get_top_erc20_tokens_by_price_movers()

Get top ERC20 tokens

Get the top ERC20 tokens by price change

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.market_data_erc20_tokens_by_price_movers import MarketDataERC20TokensByPriceMovers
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
    api_instance = moralis_evm.MarketDataApi(api_client)

    try:
        # Get top ERC20 tokens
        api_response = api_instance.get_top_erc20_tokens_by_price_movers()
        print("The response of MarketDataApi->get_top_erc20_tokens_by_price_movers:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MarketDataApi->get_top_erc20_tokens_by_price_movers: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**MarketDataERC20TokensByPriceMovers**](MarketDataERC20TokensByPriceMovers.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns an a list of ERC20 tokens with their price change |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **get_top_nft_collections_by_market_cap**
> List[MarketDataTopNFTCollectionByMarketCapInner] get_top_nft_collections_by_market_cap()

Get top NFT collections

Get the top NFT collections by market cap

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.market_data_top_nft_collection_by_market_cap_inner import MarketDataTopNFTCollectionByMarketCapInner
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
    api_instance = moralis_evm.MarketDataApi(api_client)

    try:
        # Get top NFT collections
        api_response = api_instance.get_top_nft_collections_by_market_cap()
        print("The response of MarketDataApi->get_top_nft_collections_by_market_cap:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling MarketDataApi->get_top_nft_collections_by_market_cap: %s\n" % e)
```



### Parameters

This endpoint does not need any parameter.

### Return type

[**List[MarketDataTopNFTCollectionByMarketCapInner]**](MarketDataTopNFTCollectionByMarketCapInner.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns the top NFT collections by market cap |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

