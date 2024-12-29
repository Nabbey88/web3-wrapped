# moralis_evm.ResolveWeb3DomainApi

All URIs are relative to *https://deep-index.moralis.io/api/v2.2*

Method | HTTP request | Description
------------- | ------------- | -------------
[**resolve_address**](ResolveWeb3DomainApi.md#resolve_address) | **GET** /resolve/{address}/reverse | ENS lookup by address
[**resolve_address_to_domain**](ResolveWeb3DomainApi.md#resolve_address_to_domain) | **GET** /resolve/{address}/domain | Resolve Address to Unstoppable domain
[**resolve_domain**](ResolveWeb3DomainApi.md#resolve_domain) | **GET** /resolve/{domain} | Resolve Unstoppable domain
[**resolve_ens_domain**](ResolveWeb3DomainApi.md#resolve_ens_domain) | **GET** /resolve/ens/{domain} | ENS lookup by domain


# **resolve_address**
> Ens resolve_address(address)

ENS lookup by address

Reverse resolve a given ETH address to its ENS domain.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.ens import Ens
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
    api_instance = moralis_evm.ResolveWeb3DomainApi(api_client)
    address = '0xd8da6bf26964af9d7eed9e03e53415d37aa96045' # str | The address to be resolved

    try:
        # ENS lookup by address
        api_response = api_instance.resolve_address(address)
        print("The response of ResolveWeb3DomainApi->resolve_address:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ResolveWeb3DomainApi->resolve_address: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address to be resolved | 

### Return type

[**Ens**](Ens.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns an ENS |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **resolve_address_to_domain**
> UnstoppableDomain resolve_address_to_domain(address, currency=currency)

Resolve Address to Unstoppable domain

Resolve a specific address to its Unstoppable domain

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.unstoppable_domain import UnstoppableDomain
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
    api_instance = moralis_evm.ResolveWeb3DomainApi(api_client)
    address = '0x94ef5300cbc0aa600a821ccbc561b057e456ab23' # str | The address to be resolved
    currency = eth # str | The currency to query (optional) (default to eth)

    try:
        # Resolve Address to Unstoppable domain
        api_response = api_instance.resolve_address_to_domain(address, currency=currency)
        print("The response of ResolveWeb3DomainApi->resolve_address_to_domain:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ResolveWeb3DomainApi->resolve_address_to_domain: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **address** | **str**| The address to be resolved | 
 **currency** | **str**| The currency to query | [optional] [default to eth]

### Return type

[**UnstoppableDomain**](UnstoppableDomain.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns an unstoppable domain |  -  |
**404** | Returns an unstoppable domain |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **resolve_domain**
> Resolve resolve_domain(domain, currency=currency)

Resolve Unstoppable domain

Resolve a specific Unstoppable domain to its address.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.resolve import Resolve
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
    api_instance = moralis_evm.ResolveWeb3DomainApi(api_client)
    domain = 'brad.crypto' # str | The domain to be resolved
    currency = eth # str | The currency to query (optional) (default to eth)

    try:
        # Resolve Unstoppable domain
        api_response = api_instance.resolve_domain(domain, currency=currency)
        print("The response of ResolveWeb3DomainApi->resolve_domain:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ResolveWeb3DomainApi->resolve_domain: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **domain** | **str**| The domain to be resolved | 
 **currency** | **str**| The currency to query | [optional] [default to eth]

### Return type

[**Resolve**](Resolve.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns an address |  -  |
**404** | Returns an address |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **resolve_ens_domain**
> Resolve resolve_ens_domain(domain)

ENS lookup by domain

Resolve a specific ENS domain to its address.

### Example

* Api Key Authentication (ApiKeyAuth):

```python
import moralis_evm
from moralis_evm.models.resolve import Resolve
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
    api_instance = moralis_evm.ResolveWeb3DomainApi(api_client)
    domain = 'vitalik.eth' # str | The domain to be resolved

    try:
        # ENS lookup by domain
        api_response = api_instance.resolve_ens_domain(domain)
        print("The response of ResolveWeb3DomainApi->resolve_ens_domain:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling ResolveWeb3DomainApi->resolve_ens_domain: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **domain** | **str**| The domain to be resolved | 

### Return type

[**Resolve**](Resolve.md)

### Authorization

[ApiKeyAuth](../README.md#ApiKeyAuth)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Returns an address |  -  |
**404** | Returns an address |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

