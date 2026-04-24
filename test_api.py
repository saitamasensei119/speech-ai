#!/usr/bin/env python3
"""
Test script cho FastAPI Pronunciation Assessment API
"""

import requests
import time
import os
from dotenv import load_dotenv

# Tải biến môi trường
load_dotenv()

def test_api_health():
    """Test API health endpoint"""
    try:
        response = requests.get("http://localhost:8000/")
        if response.status_code == 200:
            print("✅ API health check passed!")
            return True
        else:
            print(f"❌ API health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Cannot connect to API: {str(e)}")
        return False

def test_api_docs():
    """Test API documentation endpoint"""
    try:
        response = requests.get("http://localhost:8000/docs")
        if response.status_code == 200:
            print("✅ API docs accessible!")
            return True
        else:
            print(f"❌ API docs failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Cannot access API docs: {str(e)}")
        return False

def test_openapi_schema():
    """Test OpenAPI schema endpoint"""
    try:
        response = requests.get("http://localhost:8000/openapi.json")
        if response.status_code == 200:
            schema = response.json()
            if "paths" in schema and "/assess" in schema["paths"]:
                print("✅ API schema valid with /assess endpoint!")
                return True
            else:
                print("❌ /assess endpoint not found in schema")
                return False
        else:
            print(f"❌ API schema failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"❌ Cannot access API schema: {str(e)}")
        return False

def main():
    """Main test function"""
    print("="*60)
    print("🧪 FASTAPI PRONUNCIATION ASSESSMENT API TEST")
    print("="*60)

    # Check if API is running
    print("\n🔍 Checking API status...")

    if not test_api_health():
        print("\n❌ API is not running!")
        print("💡 Start the API with: python main.py")
        return

    if not test_api_docs():
        print("\n⚠️ API docs not accessible (but API is running)")

    if not test_openapi_schema():
        print("\n⚠️ API schema issues detected")

    print("\n" + "="*60)
    print("🎉 API tests completed!")
    print("📖 Visit: http://localhost:8000/docs for interactive API docs")
    print("🔗 Endpoint: POST http://localhost:8000/assess")
    print("="*60)

if __name__ == "__main__":
    main()