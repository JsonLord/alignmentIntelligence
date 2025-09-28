{ pkgs, ... }:
{
  packages = [
    pkgs.python3
    pkgs.pip
    pkgs.python3Packages.requests
    pkgs.python3Packages.langchain
    pkgs.python3Packages.langchain-openai
    pkgs.playwright
    pkgs.python3Packages.fastapi
    pkgs.python3Packages.uvicorn
    pkgs.python3Packages.python-dotenv
    pkgs.python3Packages.pillow # Added for image manipulation
    pkgs.git
  ];
  idx = {
    workspace = {
      # Runs when a workspace is first created
      onCreate = {
        playwright-install = "playwright install";
      };
    };
  };
}
