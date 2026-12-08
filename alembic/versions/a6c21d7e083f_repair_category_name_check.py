"""Ensure the category name check exists.

Revision ID: a6c21d7e083f
Revises: e28724105098
"""

from alembic import op

revision = "a6c21d7e083f"
down_revision = "e28724105098"
branch_labels = None
depends_on = None


def upgrade() -> None:
    # The preceding revision may have been applied before its check was added.
    # Fresh databases can already have the constraint, so do not add it twice.
    op.execute("""
        DO $$
        BEGIN
            IF NOT EXISTS (
                SELECT 1
                FROM pg_constraint
                WHERE conname = 'ck_category_name_not_empty'
                  AND conrelid = 'category'::regclass
            ) THEN
                ALTER TABLE category
                ADD CONSTRAINT ck_category_name_not_empty
                CHECK (length(trim(name)) > 0);
            END IF;
        END
        $$;
    """)


def downgrade() -> None:
    # The preceding revision defines this constraint, so keep it in place.
    pass
