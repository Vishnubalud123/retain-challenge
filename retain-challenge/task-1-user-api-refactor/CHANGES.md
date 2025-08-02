# CHANGES.md - Task 1: Legacy User Management API Refactor

## 🔧 Major Issues Identified:
1. Poor folder structure and mixed concerns (routing, logic, DB in one file)
2. Lack of data validation on user inputs
3. No proper error handling or HTTP status codes
4. Sensitive information (like password handling) not secured
5. Repetitive code and no use of reusable functions

## ✅ Changes Made:
- Separated routing, services, and database logic into separate modules
- Added basic request data validation using `pydantic`
- Implemented error handling with proper HTTP responses
- Used hashed passwords for security (with bcrypt)
- Added `.env` support for config separation

## 🤖 AI Usage:
- ChatGPT used for code suggestions, folder restructuring, and validation logic
- Manual review and testing done after generation

## 📌 Trade-Offs / Assumptions:
- Assumed app is single-user microservice and does not require auth tokens
- Continued to use Flask as base framework
- No external DB setup — continued with SQLite for simplicity

## ⏳ With More Time:
- Add JWT authentication
- Integrate logging and rate limiting
- Write full test suite for all endpoints