"""initial

Revision ID: 001
Revises: 
Create Date: 2024-01-01 00:00:00.000000

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision: str = '001'
down_revision: Union[str, None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    # Criar tabela usuarios
    op.create_table(
        'usuarios',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('username', sa.String(length=100), nullable=False),
        sa.Column('email', sa.String(length=255), nullable=False),
        sa.Column('hashed_password', sa.String(length=255), nullable=False),
        sa.Column('nome_completo', sa.String(length=255), nullable=True),
        sa.Column('is_active', sa.Boolean(), nullable=True),
        sa.Column('is_admin', sa.Boolean(), nullable=True),
        sa.Column('criado_em', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_usuarios_id'), 'usuarios', ['id'], unique=False)
    op.create_index(op.f('ix_usuarios_username'), 'usuarios', ['username'], unique=True)
    op.create_index(op.f('ix_usuarios_email'), 'usuarios', ['email'], unique=True)

    # Criar tabela produtos
    op.create_table(
        'produtos',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('nome', sa.String(length=255), nullable=False),
        sa.Column('filial', sa.String(length=100), nullable=True),
        sa.Column('origem_produto', sa.String(length=100), nullable=True),
        sa.Column('descricao_tecnica', sa.Text(), nullable=True),
        sa.Column('descricao_auxiliar', sa.Text(), nullable=True),
        sa.Column('finalidade', sa.String(length=255), nullable=True),
        sa.Column('tipo_material', sa.String(length=100), nullable=True),
        sa.Column('classe', sa.String(length=100), nullable=True),
        sa.Column('subclasses', sa.String(length=100), nullable=True),
        sa.Column('unidade_medida', sa.String(length=50), nullable=True),
        sa.Column('demanda_mensal', sa.Integer(), nullable=True),
        sa.Column('imagem_url', sa.String(length=500), nullable=True),
        sa.Column('status', sa.Boolean(), nullable=True),
        sa.Column('criado_em', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=True),
        sa.Column('atualizado_em', sa.DateTime(timezone=True), nullable=True),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_produtos_id'), 'produtos', ['id'], unique=False)
    op.create_index(op.f('ix_produtos_nome'), 'produtos', ['nome'], unique=False)
    op.create_index(op.f('ix_produtos_classe'), 'produtos', ['classe'], unique=False)
    op.create_index(op.f('ix_produtos_status'), 'produtos', ['status'], unique=False)


def downgrade() -> None:
    op.drop_index(op.f('ix_produtos_status'), table_name='produtos')
    op.drop_index(op.f('ix_produtos_classe'), table_name='produtos')
    op.drop_index(op.f('ix_produtos_nome'), table_name='produtos')
    op.drop_index(op.f('ix_produtos_id'), table_name='produtos')
    op.drop_table('produtos')
    op.drop_index(op.f('ix_usuarios_email'), table_name='usuarios')
    op.drop_index(op.f('ix_usuarios_username'), table_name='usuarios')
    op.drop_index(op.f('ix_usuarios_id'), table_name='usuarios')
    op.drop_table('usuarios')

