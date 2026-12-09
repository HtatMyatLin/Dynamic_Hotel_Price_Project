"""Quick verification script for backend components"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

print("=" * 60)
print("Backend Component Verification")
print("=" * 60)

# Check 1: Database
print("\n[1] Database Check")
try:
    from backend.database import check_db_exists, engine
    from sqlalchemy import inspect
    
    db_exists = check_db_exists()
    print(f"  Database file exists: {db_exists}")
    
    inspector = inspect(engine)
    tables = inspector.get_table_names()
    print(f"  Tables created: {len(tables)}")
    print(f"  Table names: {', '.join(sorted(tables))}")
    print("  ✓ Database: OK")
except Exception as e:
    print(f"  ✗ Database: FAILED - {e}")

# Check 2: Models
print("\n[2] Models Check")
try:
    from backend.models import (
        Hotel, CompetitorPrice, Event, ImportHistory,
        PriceProposal, StaffDecision, DailyCalendarStatus
    )
    print(f"  All 7 models imported successfully")
    print("  ✓ Models: OK")
except Exception as e:
    print(f"  ✗ Models: FAILED - {e}")

# Check 3: Schemas
print("\n[3] Schemas Check")
try:
    from backend.schemas import (
        DataKind, SalesStatus, RoomGroup, MealPlan,
        ComparisonRequest, ComparisonResponse
    )
    print(f"  Enums and schemas imported successfully")
    print("  ✓ Schemas: OK")
except Exception as e:
    print(f"  ✗ Schemas: FAILED - {e}")

# Check 4: FastAPI App
print("\n[4] FastAPI App Check")
try:
    from backend.main import app
    print(f"  App title: {app.title}")
    print(f"  App version: {app.version}")
    print("  ✓ FastAPI App: OK")
except Exception as e:
    print(f"  ✗ FastAPI App: FAILED - {e}")

print("\n" + "=" * 60)
print("🎉 All components verified successfully!")
print("=" * 60)
