import re


def is_valid_ethereum_address(address: str) -> bool:
    """
    Validate if the provided string is a valid Ethereum address.

    Args:
        address (str): The Ethereum address to validate.

    Returns:
        bool: True if valid, False otherwise.
    """
    # Check if it matches the basic pattern
    if re.fullmatch(r"^0x[a-fA-F0-9]{40}$", address):
        return True
    return False


def is_valid_solana_address(address: str) -> bool:
    """
    Validate if the provided string is a valid Solana address.

    Args:
        address (str): The Solana address to validate.

    Returns:
        bool: True if valid, False otherwise.
    """
    # Solana addresses are base58 strings, typically 32 to 44 characters long
    solana_pattern = re.compile(r"^[1-9A-HJ-NP-Za-km-z]{32,44}$")
    return bool(solana_pattern.fullmatch(address))


def validate_address(address: str) -> str:
    """
    Determine if the provided address is a valid Ethereum or Solana address.

    Args:
        address (str): The address to validate.

    Returns:
        str: 'Ethereum' if valid Ethereum address,
             'Solana' if valid Solana address,
             'Invalid' if neither.
    """
    if is_valid_ethereum_address(address):
        return "Ethereum"
    elif is_valid_solana_address(address):
        return "Solana"
    else:
        return "Invalid"
