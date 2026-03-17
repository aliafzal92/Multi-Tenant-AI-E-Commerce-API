from app.stores.models import StoreApplication, Store, ApplicationStatus
from app.users.models import User, UserRole
from app.stores.schemas import StoreApplicationCreate
from sqlmodel import Session
import uuid
from fastapi import HTTPException




def apply_for_store(data: StoreApplicationCreate, user_id: str, session: Session):
    application = StoreApplication(
        user_id=user_id,
        store_name=data.store_name,
        description=data.description
    )
    session.add(application)
    session.commit()
    session.refresh(application)
    return application


def approve_application(application_id: uuid.UUID, session: Session):
    application = session.get(StoreApplication, application_id)
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")
    application.status = ApplicationStatus.approved
    
    store = Store(
        owner_id=application.user_id,
        name=application.store_name,
        description=application.description
    )
    session.add(store)
    user = session.get(User, application.user_id)
    user.role = UserRole.store_owner
    
    session.commit()
    session.refresh(application)
    return application



def reject_application(application_id: uuid.UUID, session: Session):
    application = session.get(StoreApplication, application_id)
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")
    
    application.status = ApplicationStatus.rejected
    session.commit()
    session.refresh(application)
    return application
