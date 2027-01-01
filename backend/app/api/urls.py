#CONTAINS URL RELATED ENDPOINTS
from fastapi import APIRouter, Depends,status,HTTPException
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.models import URL
from app.schemas.url import URLCreate,URLResponse
from app.services.url_service import generate_short_code
from sqlalchemy.exc import IntegrityError
from fastapi import HTTPException
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

router=APIRouter(
    prefix="/api/v1/urls",
    tags=["URLS"]
)



#POST
# When a client sends an original URL, our backend should:
# 1. Receive the URL.
# 2. Validate it using URLCreate.
# 3. Generate a unique short code.
# 4. Create a database record using the SQLAlchemy model.
# 5. Save it in PostgreSQL.
# 6. Return the created URL details using URLResponse.
@router.post(
    "/",
    response_model=URLResponse,
    status_code=status.HTTP_201_CREATED
)
def create_url(
    request: URLCreate,
    db: Session = Depends(get_db)
):
    for attempt in range(5):

        short_code = generate_short_code()

        db_url = URL(
            original_url=str(request.original_url),
            short_code=short_code
        )

        db.add(db_url)

        try:
            db.commit()
            db.refresh(db_url)
            return db_url

        except IntegrityError as exc:
            db.rollback()

            constraint_name = getattr(
                getattr(exc.orig, "diag", None),
                "constraint_name",
            None
        )

            if constraint_name != "urls_short_code_key":
                raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="A database integrity error occurred."
            )

            if attempt == 4:
                raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail="Unable to generate a unique short code. Please try again."
            )

        except SQLAlchemyError:
            db.rollback()

            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="A database error occurred."
            )
@router.get(
    "/{short_code}",
    response_model=URLResponse
)
def get_url_details(
    short_code: str,
    db: Session = Depends(get_db)
):
    db_url = db.query(URL).filter(
        URL.short_code == short_code
    ).first()

    if db_url is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Short URL not found"
        )

    return db_url












