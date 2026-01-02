# Food Delivery System + Delivery Time Analytics

## 10-Day Implementation Plan

| Day | Task | Status |
| :--- | :--- | :--- |
| **Day 1** | **Requirement + DB schema** | ✅ Completed |
| **Day 2** | **FastAPI + Auth + User roles** | ✅ Completed |
| **Day 3** | **Restaurant & Menu CRUD** | ✅ Completed |
| **Day 4** | **Cart & Order feature** | ✅ Completed |
| **Day 5** | **Delivery partner auto-assignment** | ✅ Completed |
| **Day 6** | **Ratings & Feedback** | ✅ Completed |
| **Day 7** | **Analytics Dashboard** | ✅ Completed |
| **Day 8** | **JWT refresh token + Rate limiting** | ✅ Completed |
| **Day 9** | **Test cases** | ✅ Completed |
| Day 10 | Deployment with Docker | 🔄 Ready |

## Core Modules
- **Secure Authentication**: JWT-based login with Access/Refresh tokens and RBAC.
- **Order Processing**: Management of order lifecycle.
- **Delivery Tracking**: Updates on assignment, pickup, and delivery.
- **Analytics Dashboard**: Insights on performance and peak times.
- **Rate Limiting**: Security against brute force.

## How to Run
1. **Database Setup**:
   - Run `database_schema.sql` in MySQL Workbench.
2. **Backend Setup**:
   ```powershell
   cd backend
   pip install -r requirements.txt
   uvicorn app.main:app --reload --port 8080
   ```
3. **Documentation**:
   - Visit [http://127.0.0.1:8080/docs](http://127.0.0.1:8080/docs) for Swagger UI.
   - Base URL for API: `http://127.0.0.1:8080/api/v1`

## Database Schema Highlights
- **Users**: Roles for Admin, Owner, Partner, and Customer.
- **Deliveries**: Tracking timing for average delivery analytics.
- **Reviews**: Linked to orders with auto-rating updates for restaurants.
