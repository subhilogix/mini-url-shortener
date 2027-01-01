from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from datetime import datetime,timezone
from app.db.database import get_db
from app.models import URL
from sqlalchemy import update

router = APIRouter(
    tags=["Redirect"]
)


@router.get("/{short_code}")
def redirect_url(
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
    if (
    db_url.expires_at is not None
    and db_url.expires_at <= datetime.now(timezone.utc)
    ):
        raise HTTPException(
            status_code=status.HTTP_410_GONE,
            detail="This short URL has expired"
        )
    db.execute(
    update(URL)
    .where(URL.short_code == short_code)
    .values(click_count=URL.click_count + 1)
)

    db.commit()
    return RedirectResponse(
        url=db_url.original_url,
        status_code=status.HTTP_307_TEMPORARY_REDIRECT
    )