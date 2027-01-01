"""add date defaults

Revision ID: 774317fcaa14
Revises: 46dac39ab0b6
Create Date: 2027-01-01 12:49:54.820544

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '774317fcaa14'
down_revision: Union[str, Sequence[str], None] = '46dac39ab0b6'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.alter_column("customers", "created_at", server_default=sa.text("now()"))
    op.alter_column("repayments", "paid_at", server_default=sa.text("now()"))


def downgrade() -> None:
    op.alter_column("customers", "created_at", server_default=None)
    op.alter_column("repayments", "paid_at", server_default=None)