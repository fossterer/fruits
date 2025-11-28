# AI Coding Agent Instructions - Fruits Backend

## Project Overview
This is a **FastAPI-based RESTful API backend** for a fruits application. The project is early-stage with core dependencies installed but no implementation code yet.

### Stack
- **Framework**: FastAPI 0.122.0 (async Python web framework)
- **Validation**: Pydantic 2.12.4 (data validation via Python type hints)
- **Server**: Uvicorn 0.38.0 (ASGI web server)
- **Python**: 3.12 (inferred from .venv structure)

## Architecture Patterns

### Dependency Management Philosophy
The project follows a **hand-written `requirements.txt` approach with manual curation**:
- Top-level dependencies are explicitly listed with frozen versions for reproducibility
- This differs from `pip freeze` output, which includes all transitive dependencies
- When adding new dependencies: manually add to `requirements.txt`, then run `pip install -r requirements.txt`
- Trade-off: Manual updates prevent unexpected transitive dependency version changes, at cost of explicitness
- Future consideration: Project notes suggest exploring `pip-tools` or `poetry` for better dependency management

## Key Development Workflows

### Environment Setup
```bash
# Activate virtual environment
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Running the Application
```bash
# Start development server (typical FastAPI + Uvicorn setup)
uvicorn main:app --reload
# Default: http://localhost:8000
# Auto-generated docs: http://localhost:8000/docs (Swagger UI)
```

### Adding Dependencies
1. Add to `requirements.txt` with explicit version (e.g., `package==1.0.0`)
2. Run `pip install -r requirements.txt`
3. Do NOT use `pip freeze > requirements.txt` (project prefers manual curation)

## Code Organization Conventions

### Project Structure
```
main.py           # Application entry point, middleware configuration
models.py         # Pydantic BaseModel definitions for request/response validation
routes.py         # APIRouter with endpoint handlers
database.py       # Data access layer (currently in-memory; scales to ORM/client)
config.py         # Application settings from environment variables
.env.example      # Template for environment configuration
```

### Module Responsibilities
- **main.py**: FastAPI app initialization, middleware setup, router registration
- **models.py**: All Pydantic models for type validation and serialization
- **routes.py**: APIRouter instances with request handlers; no business logic
- **database.py**: Data access abstraction; swap implementation without changing routes
- **config.py**: Pydantic Settings for all configuration; loads from .env or defaults

### Configuration Management
- Uses **Pydantic Settings** (BaseSettings) for type-safe configuration
- All settings are environment variables with sensible development defaults
- Configuration includes: server host/port, debug mode, CORS origins and methods
- Setup: Copy `.env.example` to `.env` and customize for your environment
- Pattern:
```python
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    host: str = "127.0.0.1"
    port: int = 8000
    cors_origins: list[str] = ["http://localhost:3000"]
    
    class Config:
        env_file = ".env"
```
- Import in `main.py` as: `from config import settings`

### Pydantic Model Patterns
- Define wrapper models for collection responses (e.g., `Fruits` wraps `List[Fruit]`)
- Use `BaseModel` for all request/response contracts
- Leverage `response_model` parameter in route decorators for automatic validation and serialization
- Example from codebase:
```python
class Fruit(BaseModel):
    name: str

class Fruits(BaseModel):
    fruits: List[Fruit]

@router.get("", response_model=Fruits)
async def list_fruits():
    return Fruits(fruits=get_all_fruits())
```

### FastAPI Route Patterns
- Use **APIRouter** with prefix to organize related endpoints (see `routes.py`)
- Use **async functions** for route handlers (enables concurrency via ASGI)
- Type-hint all parameters and return values—FastAPI auto-validates request bodies via Pydantic
- Use `response_model=` to define expected response structure
- Follow naming convention: `{method}_{resource}` (e.g., `list_fruits`, `create_fruit`)
- Keep routes thin—delegate to `database.py` for data operations

## Critical Conventions

### Reproducibility Focus
- The project explicitly values **reproducible environments**: use locked versions in `requirements.txt`
- This is critical for team consistency and deployment reliability
- When debugging dependency issues, check exact versions in `requirements.txt` first

### No External Configuration Files Yet
- Configuration is externalized via environment variables in `.env` file
- Use `.env.example` as a template for required settings
- When adding new configuration: add to `Settings` class in `config.py` with appropriate defaults

## Middleware & CORS Configuration

### Current CORS Setup
- Configured to allow React development server at `http://localhost:3000`
- Uses `CORSMiddleware` from `starlette` with credentials enabled
- Pattern to follow when adding other middleware:
```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```
- Update `origins` list when adding new frontend URLs or environments

## Data Storage & State Management

### Current Pattern
- **database.py** provides a data access layer with functions like `get_all_fruits()` and `add_fruit()`
- Internally uses an in-memory dictionary (`memory_db`) as temporary storage
- No persistence—data is lost on server restart
- When implementing real database (PostgreSQL, MongoDB, etc.):
  - Replace `memory_db` dictionary with ORM client or database driver
  - Keep database function signatures unchanged so routes don't need updates
  - Use FastAPI dependency injection for database sessions if needed
  - Consider async database drivers (e.g., `sqlalchemy` with async, `motor` for MongoDB)
  - Update `requirements.txt` with database ORM/driver

## Integration Points & External Dependencies

### FastAPI Ecosystem
- **Starlette** (0.50.0): Underlying ASGI framework; used internally by FastAPI
- **Pydantic**: Used for all data validation; leverage type hints for automatic request validation
- **Uvicorn**: Production-ready ASGI server; use for all deployments

### Frontend Integration
- React frontend expected at `http://localhost:3000` (development)
- CORS middleware already configured; no additional headers needed for basic requests

### Future Considerations
- No persistence layer (database) currently implemented
- No authentication/authorization configured
- No logging framework—when adding, integrate with FastAPI's logging patterns
- When adding these, follow FastAPI best practices (dependency injection, middleware, etc.)

## When Adding New Features

1. **Define Pydantic models first** for data contracts (request/response bodies)
2. **Use async functions** for route handlers to maintain concurrency benefits
3. **Leverage FastAPI's dependency injection** for cross-cutting concerns (auth, logging, etc.)
4. **Test endpoints** via auto-generated Swagger UI at `/docs` during development
5. **Update `requirements.txt` manually** when adding dependencies (do not use `pip freeze`)

---

Last reviewed: November 25, 2025
