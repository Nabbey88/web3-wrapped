import re
from typing import Optional, Tuple

# Centralized regex patterns
EVM_PATTERN = r"^0x[a-fA-F0-9]{40}$"
SOLANA_PATTERN = r"^[123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz]{32,44}$"


def find_wallet_address(text: str) -> Tuple[Optional[str], str]:
    """Find and identify wallet address in text."""
    eth_match = re.search(EVM_PATTERN, text)
    if eth_match:
        return eth_match.group(0), "EVM"

    sol_match = re.search(SOLANA_PATTERN, text)
    if sol_match:
        return sol_match.group(0), "Solana"

    return None, "Invalid"
