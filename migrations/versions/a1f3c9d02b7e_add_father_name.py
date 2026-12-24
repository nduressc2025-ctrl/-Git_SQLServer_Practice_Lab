"""Add FatherName column

Revision ID: a1f3c9d02b7e
Revises: dcbe032e3fa0
Create Date: 2026-12-24 10:03:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision: str = 'a1f3c9d02b7e'
down_revision: Union[str, Sequence[str], None] = 'dcbe032e3fa0'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.add_column(
        'Users',
        sa.Column(
            'FatherName',
            sa.Unicode(length=150),
            nullable=False,
            server_default=sa.text("''")
        )
    )


def downgrade() -> None:
    op.drop_column('Users', 'FatherName')