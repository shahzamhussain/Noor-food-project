
from alembic import op
from sqlmodel import SQLModel

from noor_foods_api import models

revision = "0505674b73ed"
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    tables = [
        table
        for table in SQLModel.metadata.sorted_tables
        if table.name != "rider_shifts"
    ]
    SQLModel.metadata.create_all(bind=op.get_bind(), tables=tables)


def downgrade():
    SQLModel.metadata.drop_all(bind=op.get_bind())
