import sys
import subprocess
import importlib.util
import requests
from pathlib import Path

# --- Configuration ---
REQUIREMENTS_FILE = "Codebase/DeepAgents/requirements.txt"
PLAYWRIGHT_CACHE_DIR = Path.home() / ".cache" / "ms-playwright"
MCPUI_API_URL = "http://localhost:8000/api/log/"
MCPUI_REPO_URL = "https://github.com/idosal/mcp-ui.git"

# --- ANSI Colors for better output ---
class colors:
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    BOLD = '\033[1m'
    END = '\033[0m'

def print_header(message):
    print(f"\n{colors.BOLD}{colors.YELLOW}--- {message} ---{colors.END}")

def print_instructions(message):
    print(f"{colors.BLUE}{message}{colors.END}")

def check_package(package_name: str) -> bool:
    """Checks if a Python package is installed."""
    return importlib.util.find_spec(package_name) is not None

def install_packages_from_requirements():
    """Reads requirements.txt and installs any missing packages."""
    print_header("Checking Python Package Dependencies")
    try:
        with open(REQUIREMENTS_FILE, 'r') as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith('#'):
                    package_name = line.split('==')[0].split('>')[0].split('<')[0]
                    # For playwright, the import name is the same
                    import_name = package_name

                    if check_package(import_name):
                        print(f"{colors.GREEN}[✓] {package_name} is already installed.{colors.END}")
                    else:
                        print(f"Installing {package_name}...")
                        subprocess.run(
                            [sys.executable, "-m", "pip", "install", package_name],
                            check=True,
                            capture_output=True,
                            text=True
                        )
                        print(f"{colors.GREEN}[✓] Successfully installed {package_name}.{colors.END}")
    except FileNotFoundError:
        print(f"{colors.RED}Error: {REQUIREMENTS_FILE} not found. Cannot install packages.{colors.END}")
        sys.exit(1)
    except subprocess.CalledProcessError as e:
        print(f"{colors.RED}Error installing packages: {e.stderr}{colors.END}")
        sys.exit(1)

def check_playwright_browsers() -> bool:
    """Checks if Playwright's browser binaries seem to be installed."""
    return PLAYWRIGHT_CACHE_DIR.exists() and any(PLAYWRIGHT_CACHE_DIR.iterdir())

def install_playwright_browsers():
    """Runs the 'playwright install' command to get browser binaries."""
    print_header("Checking Playwright Browser Binaries")
    if check_playwright_browsers():
        print(f"{colors.GREEN}[✓] Playwright browser cache found.{colors.END}")
        print("Running 'playwright install' to ensure they are up-to-date (this may be quick).")
    else:
        print("Playwright browser cache not found. Starting installation (this may take a few minutes)...")
    
    try:
        subprocess.run(
            [sys.executable, "-m", "playwright", "install"],
            check=True,
            capture_output=True,
            text=True
        )
        print(f"{colors.GREEN}[✓] Playwright browsers are installed and up-to-date.{colors.END}")
    except subprocess.CalledProcessError as e:
        print(f"{colors.RED}Error installing Playwright browsers: {e.stderr}{colors.END}")
        sys.exit(1)

def check_mcpui_server():
    """Checks if the mcp-ui server is running and accessible."""
    print_header("Checking for MCP-UI Visual Log Server")
    try:
        response = requests.get(MCPUI_API_URL, timeout=3)
        if response.status_code == 405:
             print(f"{colors.GREEN}[✓] MCP-UI server is running at {MCPUI_API_URL}{colors.END}")
        else:
             print(f"{colors.YELLOW}[?] MCP-UI server responded unexpectedly (Status: {response.status_code}). Assuming it's running.{colors.END}")

    except requests.exceptions.ConnectionError:
        print(f"{colors.RED}[✗] MCP-UI server is NOT running at {MCPUI_API_URL}{colors.END}")
        print_instructions(
            "\nThe agent's visual log server is a required external dependency.\n"
            "To install and run it, you need Git and Docker installed.\n"
            "Then, run the following commands in a SEPARATE terminal:\n\n"
            f"  1. git clone {MCPUI_REPO_URL}\n"
            "  2. cd mcp-ui\n"
            "  3. docker-compose up -d\n\n"
            "After starting the server, you can run the agent."
        )
        sys.exit(1)
    except requests.exceptions.Timeout:
        print(f"{colors.RED}[✗] Connection to MCP-UI server timed out.{colors.END}")
        sys.exit(1)

def main():
    """Main function to run the full environment setup check."""
    print(f"{colors.BOLD}Starting full environment setup for the Cognitive Agent...{colors.END}")
    print("This will check both the agent's client libraries and its external server dependencies.")

    install_packages_from_requirements()
    install_playwright_browsers()
    
    check_mcpui_server()

    print_header("Setup Complete")
    print(f"{colors.GREEN}All components appear to be correctly set up.{colors.END}")
    print("You are ready to run the agent.")

if __name__ == "__main__":
    main()