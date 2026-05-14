#!/usr/bin/env python3
"""
EtherGigs Backend API Testing Script
Tests all API endpoints and page routes for the EtherGigs application
"""

import requests
import json
import sys
from datetime import datetime

# Base URL from environment
BASE_URL = "https://ethergigs-demo.preview.emergentagent.com"
API_BASE = f"{BASE_URL}/api"

def test_api_endpoints():
    """Test all API endpoints"""
    print("=" * 60)
    print("TESTING API ENDPOINTS")
    print("=" * 60)
    
    results = {}
    
    # Test 1: GET /api/ (root endpoint)
    print("\n1. Testing GET /api/")
    try:
        response = requests.get(f"{API_BASE}/", timeout=10)
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"   Response: {data}")
            if data.get("message") == "Hello World":
                results["GET /api/"] = "✅ PASS"
                print("   ✅ PASS - Correct response")
            else:
                results["GET /api/"] = "❌ FAIL - Wrong message"
                print("   ❌ FAIL - Wrong message")
        else:
            results["GET /api/"] = f"❌ FAIL - Status {response.status_code}"
            print(f"   ❌ FAIL - Status {response.status_code}")
    except Exception as e:
        results["GET /api/"] = f"❌ ERROR - {str(e)}"
        print(f"   ❌ ERROR: {e}")
    
    # Test 2: GET /api/root
    print("\n2. Testing GET /api/root")
    try:
        response = requests.get(f"{API_BASE}/root", timeout=10)
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"   Response: {data}")
            if data.get("message") == "Hello World":
                results["GET /api/root"] = "✅ PASS"
                print("   ✅ PASS - Correct response")
            else:
                results["GET /api/root"] = "❌ FAIL - Wrong message"
                print("   ❌ FAIL - Wrong message")
        else:
            results["GET /api/root"] = f"❌ FAIL - Status {response.status_code}"
            print(f"   ❌ FAIL - Status {response.status_code}")
    except Exception as e:
        results["GET /api/root"] = f"❌ ERROR - {str(e)}"
        print(f"   ❌ ERROR: {e}")
    
    # Test 3: POST /api/status (create status check)
    print("\n3. Testing POST /api/status")
    try:
        test_data = {
            "client_name": "EtherGigs Test Client"
        }
        response = requests.post(f"{API_BASE}/status", 
                               json=test_data, 
                               headers={"Content-Type": "application/json"},
                               timeout=10)
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"   Response: {data}")
            if "id" in data and "client_name" in data and "timestamp" in data:
                results["POST /api/status"] = "✅ PASS"
                print("   ✅ PASS - Status check created successfully")
            else:
                results["POST /api/status"] = "❌ FAIL - Missing required fields"
                print("   ❌ FAIL - Missing required fields in response")
        else:
            results["POST /api/status"] = f"❌ FAIL - Status {response.status_code}"
            print(f"   ❌ FAIL - Status {response.status_code}")
            if response.text:
                print(f"   Response: {response.text}")
    except Exception as e:
        results["POST /api/status"] = f"❌ ERROR - {str(e)}"
        print(f"   ❌ ERROR: {e}")
    
    # Test 4: GET /api/status (retrieve status checks)
    print("\n4. Testing GET /api/status")
    try:
        response = requests.get(f"{API_BASE}/status", timeout=10)
        print(f"   Status: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"   Response: Found {len(data)} status checks")
            if isinstance(data, list):
                results["GET /api/status"] = "✅ PASS"
                print("   ✅ PASS - Status checks retrieved successfully")
                # Show first few entries if any
                if data:
                    print(f"   Sample entry: {data[0] if data else 'None'}")
            else:
                results["GET /api/status"] = "❌ FAIL - Response not a list"
                print("   ❌ FAIL - Response should be a list")
        else:
            results["GET /api/status"] = f"❌ FAIL - Status {response.status_code}"
            print(f"   ❌ FAIL - Status {response.status_code}")
    except Exception as e:
        results["GET /api/status"] = f"❌ ERROR - {str(e)}"
        print(f"   ❌ ERROR: {e}")
    
    # Test 5: POST /api/status without required field (error handling)
    print("\n5. Testing POST /api/status (error handling)")
    try:
        response = requests.post(f"{API_BASE}/status", 
                               json={}, 
                               headers={"Content-Type": "application/json"},
                               timeout=10)
        print(f"   Status: {response.status_code}")
        if response.status_code == 400:
            data = response.json()
            print(f"   Response: {data}")
            if "error" in data and "client_name is required" in data["error"]:
                results["POST /api/status (error)"] = "✅ PASS"
                print("   ✅ PASS - Error handling works correctly")
            else:
                results["POST /api/status (error)"] = "❌ FAIL - Wrong error message"
                print("   ❌ FAIL - Wrong error message")
        else:
            results["POST /api/status (error)"] = f"❌ FAIL - Expected 400, got {response.status_code}"
            print(f"   ❌ FAIL - Expected 400, got {response.status_code}")
    except Exception as e:
        results["POST /api/status (error)"] = f"❌ ERROR - {str(e)}"
        print(f"   ❌ ERROR: {e}")
    
    return results

def test_page_routes():
    """Test all page routes return 200 status"""
    print("\n" + "=" * 60)
    print("TESTING PAGE ROUTES")
    print("=" * 60)
    
    pages = [
        ("/", "Homepage"),
        ("/gigs", "Gigs marketplace"),
        ("/gig-details?id=gig1", "Gig details"),
        ("/cart", "Cart page"),
        ("/checkout", "Checkout page"),
        ("/dashboard", "Dashboard page"),
        ("/admin", "Admin page")
    ]
    
    results = {}
    
    for path, description in pages:
        print(f"\nTesting {description}: {path}")
        try:
            url = f"{BASE_URL}{path}"
            response = requests.get(url, timeout=15)
            print(f"   Status: {response.status_code}")
            
            if response.status_code == 200:
                results[path] = "✅ PASS"
                print(f"   ✅ PASS - {description} loads successfully")
                # Check if it's actually HTML content
                if "text/html" in response.headers.get("content-type", ""):
                    print("   📄 HTML content confirmed")
                else:
                    print(f"   ⚠️  Content-Type: {response.headers.get('content-type', 'unknown')}")
            else:
                results[path] = f"❌ FAIL - Status {response.status_code}"
                print(f"   ❌ FAIL - Status {response.status_code}")
                
        except Exception as e:
            results[path] = f"❌ ERROR - {str(e)}"
            print(f"   ❌ ERROR: {e}")
    
    return results

def print_summary(api_results, page_results):
    """Print test summary"""
    print("\n" + "=" * 60)
    print("TEST SUMMARY")
    print("=" * 60)
    
    print("\nAPI ENDPOINTS:")
    for endpoint, result in api_results.items():
        print(f"  {endpoint}: {result}")
    
    print("\nPAGE ROUTES:")
    for page, result in page_results.items():
        print(f"  {page}: {result}")
    
    # Count results
    api_pass = sum(1 for r in api_results.values() if r.startswith("✅"))
    api_total = len(api_results)
    page_pass = sum(1 for r in page_results.values() if r.startswith("✅"))
    page_total = len(page_results)
    
    print(f"\nAPI ENDPOINTS: {api_pass}/{api_total} passed")
    print(f"PAGE ROUTES: {page_pass}/{page_total} passed")
    print(f"OVERALL: {api_pass + page_pass}/{api_total + page_total} tests passed")
    
    return api_pass == api_total and page_pass == page_total

def main():
    """Main test execution"""
    print("EtherGigs Backend Testing")
    print(f"Base URL: {BASE_URL}")
    print(f"API Base: {API_BASE}")
    print(f"Test Time: {datetime.now().isoformat()}")
    
    # Run API tests
    api_results = test_api_endpoints()
    
    # Run page tests
    page_results = test_page_routes()
    
    # Print summary
    all_passed = print_summary(api_results, page_results)
    
    # Exit with appropriate code
    sys.exit(0 if all_passed else 1)

if __name__ == "__main__":
    main()