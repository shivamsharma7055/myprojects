"""change task id name into task_id

Revision ID: ec04b2ac5d04
Revises: ba2efe82fc45
Create Date: 2026-08-29 14:02:28.266006

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = 'ec04b2ac5d04'
down_revision: Union[str, Sequence[str], None] = 'ba2efe82fc45'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade():
    op.alter_column(
        'user_task',
        'id',
        new_column_name='task_id'
    )

def downgrade():
    op.alter_column(
        'user_task',
        'task_id',
        new_column_name='id'
    )
