#!/bin/bash

echo "📦 Comandos Git - Sistema de Produtos"
echo ""
echo "Escolha uma opção:"
echo "1. Inicializar repositório Git e fazer primeiro commit"
echo "2. Ver status dos arquivos"
echo "3. Adicionar todos os arquivos"
echo "4. Fazer commit"
echo "5. Ver histórico de commits"
echo ""
read -p "Opção: " opcao

case $opcao in
  1)
    echo "Inicializando repositório..."
    git init
    git add .
    echo ""
    read -p "Mensagem do commit: " mensagem
    git commit -m "$mensagem"
    echo ""
    echo "✅ Repositório inicializado e primeiro commit feito!"
    echo ""
    echo "Próximos passos:"
    echo "1. Crie um repositório no GitHub/GitLab"
    echo "2. Execute: git remote add origin URL_DO_REPOSITORIO"
    echo "3. Execute: git push -u origin main"
    ;;
  2)
    git status
    ;;
  3)
    git add .
    echo "✅ Arquivos adicionados!"
    ;;
  4)
    read -p "Mensagem do commit: " mensagem
    git commit -m "$mensagem"
    ;;
  5)
    git log --oneline -10
    ;;
  *)
    echo "Opção inválida"
    ;;
esac
