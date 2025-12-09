#!/bin/bash

echo "🚀 Iniciando Sistema de Cadastro de Produtos..."
echo ""

# Verificar se Docker está instalado
if ! command -v docker &> /dev/null; then
    echo "❌ Docker não está instalado. Por favor, instale o Docker primeiro."
    exit 1
fi

# Verificar se Docker Compose está instalado
if ! command -v docker-compose &> /dev/null; then
    echo "❌ Docker Compose não está instalado. Por favor, instale o Docker Compose primeiro."
    exit 1
fi

echo "📦 Construindo e iniciando containers..."
docker-compose up -d --build

echo ""
echo "⏳ Aguardando serviços iniciarem..."
sleep 10

echo ""
echo "✅ Serviços iniciados!"
echo ""
echo "📍 Acesse:"
echo "   - Frontend:  http://localhost:5173"
echo "   - Backend:   http://localhost:8000"
echo "   - Swagger:   http://localhost:8000/docs"
echo "   - PgAdmin:   http://localhost:5050"
echo ""
echo "🔐 Credenciais:"
echo "   - Username: admin"
echo "   - Password: admin123"
echo ""
echo "📊 Para ver os logs:"
echo "   docker-compose logs -f"
echo ""
echo "🛑 Para parar os serviços:"
echo "   docker-compose down"
echo ""

