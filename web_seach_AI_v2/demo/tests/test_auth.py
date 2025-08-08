#!/usr/bin/env python3

import os
import json
import requests
from dotenv import load_dotenv

def test_tavily_auth():
    print(f"📁 Current working directory: {os.getcwd()}")
    
    # Try to load .env file explicitly
    env_path = os.path.join(os.getcwd(), ".env")
    print(f"🔍 Looking for .env file at: {env_path}")
    print(f"📄 .env file exists: {os.path.exists(env_path)}")
    
    load_result = load_dotenv(override=True)
    print(f"🔄 load_dotenv() result: {load_result}")
    
    api_key = os.getenv("TAVILY_API_KEY")
    if not api_key:
        print("❌ TAVILY_API_KEY not found")
        print("🔍 Available environment variables:")
        for key in os.environ:
            if "API" in key.upper():
                print(f"  {key}: {os.environ[key][:10]}...")
        return
    
    print(f"🔑 Testing with API key: {api_key[:10]}...")
    
    if api_key.startswith("your"):
        print("❌ API key appears to be a placeholder value!")
        print("Please replace 'your_tavily_api_key_here' with your actual API key")
        return
    
    base_url = "https://api.tavily.com"
    test_query = "latest AI news"
    
    # Test different authentication methods
    auth_methods = [
        {
            "name": "Authorization Bearer",
            "headers": {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {api_key}"
            },
            "payload": {
                "query": test_query,
                "max_results": 3
            }
        },
        {
            "name": "X-API-Key Header",
            "headers": {
                "Content-Type": "application/json",
                "X-API-Key": api_key
            },
            "payload": {
                "query": test_query,
                "max_results": 3
            }
        },
        {
            "name": "API Key in Body",
            "headers": {
                "Content-Type": "application/json"
            },
            "payload": {
                "api_key": api_key,
                "query": test_query,
                "max_results": 3
            }
        }
    ]
    
    for method in auth_methods:
        print(f"\n🔄 Testing: {method['name']}")
        print(f"Headers: {method['headers']}")
        print(f"Payload: {json.dumps(method['payload'], indent=2)}")
        
        try:
            response = requests.post(
                f"{base_url}/search",
                json=method["payload"],
                headers=method["headers"],
                timeout=10
            )
            
            print(f"Status: {response.status_code}")
            
            if response.status_code == 200:
                print("✅ SUCCESS!")
                data = response.json()
                print(f"Results: {len(data.get('results', []))}")
                break
            else:
                print(f"❌ Failed: {response.text}")
                
        except Exception as e:
            print(f"❌ Exception: {str(e)}")

if __name__ == "__main__":
    test_tavily_auth()