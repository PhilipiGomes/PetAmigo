from .app.db import SessionLocal, Base, engine
from .app.entities.users import model as um
from passlib.hash import bcrypt

def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        if not db.query(um.User).filter(um.User.email=='demo@pet.com').first():
            user = um.User(name='Demo', email='demo@pet.com', phone='9999', password_hash=bcrypt.hash('secret'))
            db.add(user)
        db.commit()
    finally:
        db.close()

if __name__ == '__main__':
    seed()
    print('Seed done')
