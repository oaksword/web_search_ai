#!/usr/bin/env python3

import os
from dotenv import load_dotenv

def test_env_loading():
    print("🔍 Testing environment variable loading...")
    print("=" * 50)
    
    # Check current working directory
    print(f"Current working directory: {os.getcwd()}")
    
    # Check if .env file exists
    env_file = ".env"
    if os.path.exists(env_file):
        print(f"✅ .env file found at: {os.path.abspath(env_file)}")
        
        # Read .env file directly
        with open(env_file, 'r') as f:
            content = f.read()
        print(f"📄 .env file contents:")
        print(content)
    else:
        print(f"❌ .env file not found at: {os.path.abspath(env_file)}")
    
    print("\n" + "=" * 50)
    print("🔄 Loading environment variables...")
    
    # Load environment variables
    result = load_dotenv()
    print(f"load_dotenv() result: {result}")
    
    # Check environment variables
    openrouter_key = os.getenv("OPENROUTER_API_KEY")
    tavily_key = os.getenv("TAVILY_API_KEY")
    
    print(f"\n📋 Environment variables after loading:")
    print(f"OPENROUTER_API_KEY: {openrouter_key[:15] if openrouter_key else 'None'}...")
    print(f"TAVILY_API_KEY: {tavily_key[:15] if tavily_key else 'None'}...")
    
    # Check if they're the placeholder values
    if tavily_key and tavily_key.startswith("your"):
        print("❌ TAVILY_API_KEY appears to be a placeholder value")
    elif tavily_key:
        print("✅ TAVILY_API_KEY appears to be a real API key")
    else:
        print("❌ TAVILY_API_KEY is None or empty")
    
    if openrouter_key and openrouter_key.startswith("your"):
        print("❌ OPENROUTER_API_KEY appears to be a placeholder value")
    elif openrouter_key:
        print("✅ OPENROUTER_API_KEY appears to be a real API key")
    else:
        print("❌ OPENROUTER_API_KEY is None or empty")

if __name__ == "__main__":
    test_env_loading()