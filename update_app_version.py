import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from sqlalchemy import Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base

# Create a base class
Base = declarative_base()

# Define a model
# ---------------------------------------- d_7 ----------------------------------------
class Partner(Base):
    __tablename__ = 'partner_partner'

    id = Column(Integer, primary_key=True)
    domain_slug = Column(String)
    status = Column(String)
    vm_name = Column(String)
    name_en = Column(String)
    name_th = Column(String)
    ext_ip = Column(String)
    int_ip = Column(String)
    app_ver = Column(String)

host = os.getenv('POSTGRES_HOST')
user = os.getenv('POSTGRES_USER')
password = os.getenv('DB_PASSWORD')  # Retrieve database password from environment variable
# Create an engine
engine = create_engine(f'postgresql://{user}:{password}@{host}:5432/d_7')

def update_partner_status():
    # Create a session
    Session = sessionmaker(bind=engine)
    session = Session()
    partner_to_update = session.query(Partner).filter_by(id=1).first()
    if partner_to_update:
        if partner_to_update.app_ver is None:
            partner_to_update.app_ver = '0.0.0'
            session.commit()
            print("Partner updated successfully with app version 0.0.0")
        else:
            patch_version_digits = partner_to_update.app_ver.split('.')
            patch_version_digits[-1] = str(int(patch_version_digits[-1]) + 1)
            partner_to_update.app_ver = '.'.join(patch_version_digits)
            session.commit()
            print(f"Partner updated successfully with app version {partner_to_update.app_ver}")
    else:
        print("Partner not found.")

if __name__ == "__main__":
    update_partner_status()