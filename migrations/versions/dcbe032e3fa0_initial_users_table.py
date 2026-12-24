"""Initial Users table

Revision ID: dcbe032e3fa0
Revises:
Create Date: 2026-12-23 16:59:05.283315

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import mssql

# revision identifiers, used by Alembic.
revision: str = 'dcbe032e3fa0'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table('Users',
    sa.Column('UserId', sa.Integer(), autoincrement=True, nullable=False),
    sa.Column('Name', sa.Unicode(length=150), nullable=False),
    sa.Column('Email', sa.Unicode(length=255), nullable=False),
    sa.Column('Phone', sa.Unicode(length=30), nullable=False),
    sa.Column('CreatedAt', mssql.DATETIME2(), server_default=sa.text('SYSUTCDATETIME()'), nullable=False),
    sa.PrimaryKeyConstraint('UserId')
    )


def downgrade() -> None:
    op.drop_table('Users')
