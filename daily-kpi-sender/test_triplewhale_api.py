#!/usr/bin/env python3
"""
Triple Whale API Endpoint Tester
Tests different API endpoints to find the correct one for your account
"""

import os
import requests
import json
from dotenv import load_dotenv

load_dotenv()

def test_triplewhale_endpoints():
    """Test various Triple Whale API endpoints to find working ones"""
    
    api_key = os.environ.get('TRIPLEWHALE_API_KEY')
    account_id = os.environ.get('TRIPLEWHALE_ACCOUNT_ID')  # shop-happy-aging.myshopify.com
    
    if not api_key or not account_id:
        print("❌ Missing API credentials in .env file")
        return
    
    print(f"Testing Triple Whale API for account: {account_id}")
    print(f"API Key: {api_key[:20]}...")
    print("=" * 60)
    
    headers = {
        'Authorization': f'Bearer {api_key}',
        'Content-Type': 'application/json',
        'x-api-key': api_key  # Alternative header format
    }
    
    # Based on the GitHub docs, try these endpoints
    test_endpoints = [
        # Summary endpoints (most likely for KPIs)
        'https://api.triplewhale.com/api/v2/summary-page',
        'https://api.triplewhale.com/api/v1/summary-page', 
        'https://api.triplewhale.com/summary-page',
        
        # User/account info
        'https://api.triplewhale.com/api/v2/users/api-keys/me',
        
        # Metrics endpoints
        'https://api.triplewhale.com/api/v2/tw-metrics',
        'https://api.triplewhale.com/tw-metrics',
        
        # Shop-specific endpoints
        f'https://api.triplewhale.com/api/v2/shops/{account_id}/summary',
        f'https://api.triplewhale.com/api/v2/attribution/{account_id}/summary',
        
        # Alternative base URLs
        'https://app.triplewhale.com/api/v2/summary',
        'https://app.triplewhale.com/api/summary'
    ]
    
    working_endpoints = []
    
    for endpoint in test_endpoints:
        try:
            print(f"Testing: {endpoint}")
            
            # Try with different date parameters
            params = {
                'start_date': '2025-09-23',
                'end_date': '2025-09-23',
                'shop': account_id,
                'shop_id': account_id
            }
            
            response = requests.get(endpoint, headers=headers, params=params, timeout=15)
            
            print(f"  Status: {response.status_code}")
            
            if response.status_code == 200:
                print(f"  ✅ SUCCESS!")
                data = response.json()
                print(f"  Response keys: {list(data.keys()) if isinstance(data, dict) else 'Not a dict'}")
                print(f"  Sample: {json.dumps(data, indent=2)[:200]}...")
                working_endpoints.append((endpoint, data))
                
            elif response.status_code == 401:
                print(f"  ❌ Authentication failed")
                
            elif response.status_code == 403:
                print(f"  ❌ Access forbidden - check API scopes")
                
            elif response.status_code == 404:
                print(f"  ⚠️ Not found")
                
            else:
                print(f"  ⚠️ Status: {response.status_code}")
                print(f"  Response: {response.text[:100]}...")
                
        except Exception as e:
            print(f"  ❌ Error: {e}")
        
        print()
    
    print("=" * 60)
    if working_endpoints:
        print(f"✅ Found {len(working_endpoints)} working endpoints:")
        for endpoint, data in working_endpoints:
            print(f"  - {endpoint}")
        print("\nUse the first working endpoint in your main script!")
    else:
        print("❌ No working endpoints found. Possible issues:")
        print("  1. API key doesn't have correct scopes")
        print("  2. Account ID format is wrong") 
        print("  3. API base URL has changed")
        print("  4. Need different authentication method")

if __name__ == '__main__':
    test_triplewhale_endpoints()
