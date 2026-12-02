"""
Basic tests for VaultEdge Crypto Trading Bot.
"""

import os
import sys
import tempfile
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))


def test_config_loading():
    """Test that config.txt can be loaded correctly."""
    from main import load_config

    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".txt", delete=False
    ) as f:
        f.write("EXCHANGE=binance\n")
        f.write("API_KEY=test_key\n")
        f.write("API_SECRET=test_secret\n")
        f.write("SYMBOL=BTC/USDT\n")
        f.write("STRATEGY=dca\n")
        temp_path = f.name

    try:
        config = load_config(temp_path)
        assert config["EXCHANGE"] == "binance"
        assert config["API_KEY"] == "test_key"
        assert config["SYMBOL"] == "BTC/USDT"
        assert config["STRATEGY"] == "dca"
        print("✓ Config loading test passed")
    finally:
        os.unlink(temp_path)


def test_config_missing_file():
    """Test that missing config file raises appropriate error."""
    from main import load_config

    try:
        load_config("nonexistent_file.txt")
        assert False, "Should have exited"
    except SystemExit:
        print("✓ Missing config test passed")


def test_config_missing_keys():
    """Test that missing required keys are detected."""
    from main import load_config

    with tempfile.NamedTemporaryFile(
        mode="w", suffix=".txt", delete=False
    ) as f:
        f.write("EXCHANGE=binance\n")
        # Missing API_KEY, API_SECRET, SYMBOL
        temp_path = f.name

    try:
        load_config(temp_path)
        assert False, "Should have exited"
    except SystemExit:
        print("✓ Missing keys test passed")
    finally:
        os.unlink(temp_path)


if __name__ == "__main__":
    test_config_loading()
    test_config_missing_file()
    test_config_missing_keys()
    print("\nAll tests passed!")