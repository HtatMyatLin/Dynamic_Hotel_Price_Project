"""
Comprehensive API Test Suite for Backend
Member 6: FastAPI Backend Testing
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi.testclient import TestClient
from backend.main import app

print("=" * 60)
print("Testing FastAPI Backend - Member 6")
print("=" * 60)

client = TestClient(app)
test_results = {"passed": 0, "failed": 0, "errors": []}

# Test 1: Health Check
print("\n[Test 1] GET / (Health Check)")
try:
    response = client.get("/")
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert data["member"] == "M6"
    print("✓ PASS")
    test_results["passed"] += 1
except Exception as e:
    print(f"✗ FAIL: {e}")
    test_results["failed"] += 1
    test_results["errors"].append(f"Test 1: {e}")

# Test 2: Sample Hotel Endpoint
print("\n[Test 2] GET /api/v1/sample-hotel")
try:
    response = client.get("/api/v1/sample-hotel")
    print(f"Status Code: {response.status_code}")
    data = response.json()
    print(f"Data Kind: {data.get('data_kind')}")
    print(f"Dataset Version: {data.get('dataset_version')}")
    print(f"Hotel Name: {data.get('own_hotel', {}).get('hotel_name')}")
    print(f"Current Price: {data.get('own_hotel', {}).get('current_price_yen')} yen")
    print(f"Recommended Price: {data.get('own_hotel', {}).get('recommended_price_yen')} yen")
    print(f"Competitors Count: {len(data.get('competitors', []))}")
    
    assert response.status_code == 200
    assert data["data_kind"] == "SAMPLE"
    assert "own_hotel" in data
    assert "competitors" in data
    print("✓ PASS")
    test_results["passed"] += 1
except Exception as e:
    print(f"✗ FAIL: {e}")
    test_results["failed"] += 1
    test_results["errors"].append(f"Test 2: {e}")

# Test 3: OpenAPI Docs
print("\n[Test 3] GET /docs (Swagger UI)")
try:
    response = client.get("/docs")
    print(f"Status Code: {response.status_code}")
    assert response.status_code == 200
    print("✓ PASS - Swagger UI accessible")
    test_results["passed"] += 1
except Exception as e:
    print(f"✗ FAIL: {e}")
    test_results["failed"] += 1
    test_results["errors"].append(f"Test 3: {e}")

# Test 4: CORS Headers
print("\n[Test 4] CORS Headers Check")
try:
    response = client.get("/", headers={"Origin": "http://localhost:3000"})
    print(f"Status Code: {response.status_code}")
    headers = response.headers
    print(f"Access-Control-Allow-Origin: {headers.get('access-control-allow-origin', 'NOT SET')}")
    assert response.status_code == 200
    assert "access-control-allow-origin" in headers
    print("✓ PASS - CORS enabled")
    test_results["passed"] += 1
except Exception as e:
    print(f"✗ FAIL: {e}")
    test_results["failed"] += 1
    test_results["errors"].append(f"Test 4: {e}")

# Test 5: Database Tables
print("\n[Test 5] Database Tables Verification")
try:
    from backend.database import engine
    from sqlalchemy import inspect
    
    inspector = inspect(engine)
    tables = inspector.get_table_names()
    print(f"Tables created: {len(tables)}")
    for table in sorted(tables):
        columns = inspector.get_columns(table)
        print(f"  - {table} ({len(columns)} columns)")
    
    expected_tables = ["hotels", "competitor_prices", "events", "import_history", 
                      "price_proposals", "staff_decisions", "daily_calendar_status"]
    
    for expected in expected_tables:
        assert expected in tables, f"Missing table: {expected}"
    
    print("✓ PASS - All 7 tables created")
    test_results["passed"] += 1
except Exception as e:
    print(f"✗ FAIL: {e}")
    test_results["failed"] += 1
    test_results["errors"].append(f"Test 5: {e}")

# Summary
print("\n" + "=" * 60)
print("TEST SUMMARY")
print("=" * 60)
print(f"Total Tests: {test_results['passed'] + test_results['failed']}")
print(f"✓ Passed: {test_results['passed']}")
print(f"✗ Failed: {test_results['failed']}")

if test_results["failed"] > 0:
    print("\nErrors:")
    for error in test_results["errors"]:
        print(f"  - {error}")
    sys.exit(1)
else:
    print("\n🎉 All tests passed!")
    sys.exit(0)
